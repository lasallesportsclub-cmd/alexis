"""Son des versions « voix off » (format TikTok demandé le 16/12/2026) : minutage, voix, musique et bruitages.

Les répliques sont des fichiers <id>.wav (j1…j8, p1…p8) rangés hors dépôt (par défaut ~/voix-janvier/kk, voix
provisoire Kokoro ff_siwis ; une voix humaine se dépose dans un autre dossier, mêmes noms, et passe par --voix).
Pour chaque vidéo :
  1. chaque réplique est rééchantillonnée en 48 kHz et débarrassée de ses silences de début et de fin ;
  2. minutage : réplique après réplique, avec un souffle de PAUSE secondes ; chaque scène commence AVANCE s avant sa
     réplique (l'image coupe juste avant la voix) ; _communs/minutage_<vidéo>.json, lu par tools/build_voix.py ;
  3. mixage : voix, lit musical original (synthèse, graine fixe, 120 BPM) baissé sous la voix (compression par la voix),
     bruitages sur chaque coupe et chaque carte qui arrive ; −14 LUFS intégrés, crête vraie ≤ −2,4 dBTP avant AAC.
Sorties : _communs/mix_<vidéo>.wav (avec musique) et _communs/voixseule_<vidéo>.wav (voix et bruitages, pour poser
une musique de la Sound Collection dans Instagram).

Usage : python3 tools/son_voix.py janvier|premium [--voix DOSSIER] [--version NOM]
        (avec --version, les fichiers portent le suffixe _NOM : une version par voix, par ex. nika ou algenib)
"""
import importlib.util
import json
import os
import sys

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import fftconvolve, resample_poly

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import build_voix as bv  # noqa: E402  (textes et cartes)

_spec = importlib.util.spec_from_file_location(
    "musique_chrono", os.path.join(ICI, "..", "..", "lecube-chrono", "tools", "musique.py"))
m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(m)
SR = m.SR

DEBUT, PAUSE, AVANCE, QUEUE = 0.15, 0.24, 0.12, 1.7
HARMONIE = {
    "janvier": (["Dm", "Bb", "F", "C"], {"Dm": 38, "Bb": 34, "F": 41, "C": 36},
                {"Dm": [50, 57, 62, 65], "Bb": [50, 53, 58, 62], "F": [48, 53, 57, 60], "C": [48, 52, 55, 60]},
                {"Dm": [62, 65, 69, 74], "Bb": [62, 65, 70, 74], "F": [60, 65, 69, 72], "C": [60, 64, 67, 72]}),
    "premium": (["F", "C", "Dm", "Bb"], {"F": 41, "C": 36, "Dm": 38, "Bb": 34},
                {"F": [53, 57, 60, 65], "C": [52, 55, 60, 64], "Dm": [50, 57, 62, 65], "Bb": [50, 53, 58, 62]},
                {"F": [65, 69, 72, 77], "C": [64, 67, 72, 76], "Dm": [62, 65, 69, 74], "Bb": [62, 65, 70, 74]}),
}


def charger(chemin):
    y, sr = sf.read(chemin, always_2d=True)
    y = y.mean(axis=1)
    if sr != SR:
        g = np.gcd(sr, SR)
        y = resample_poly(y, SR // g, sr // g)
    seuil = 10 ** (-42 / 20) * np.max(np.abs(y))
    idx = np.where(np.abs(y) > seuil)[0]
    a, b = max(0, idx[0] - int(0.02 * SR)), min(len(y), idx[-1] + int(0.06 * SR))
    y = y[a:b]
    f = np.ones(len(y))
    k = int(0.01 * SR)
    f[:k] = np.linspace(0, 1, k)
    f[-k:] = np.linspace(1, 0, k)
    return y * f


def minutage(cle, dossier):
    repl, t = [], DEBUT
    voix = []
    for r in bv.SCRIPTS[cle]:
        y = charger(os.path.join(dossier, f"{r['id']}.wav"))
        repl.append({"id": r["id"], "debut": round(t, 3), "duree": round(len(y) / SR, 3)})
        voix.append((t, y))
        t += len(y) / SR + PAUSE
    fin = round((t - PAUSE + QUEUE) * bv.FPS) / bv.FPS
    scenes = []
    for i, r in enumerate(repl):
        a = 0.0 if i == 0 else round((r["debut"] - AVANCE) * bv.FPS) / bv.FPS
        scenes.append({"id": r["id"], "debut": a})
    for i, s in enumerate(scenes):
        s["fin"] = scenes[i + 1]["debut"] if i + 1 < len(scenes) else fin
    return {"duree": fin, "repliques": repl, "scenes": scenes}, voix


def pincee(midi, d=0.4):
    t = m.tps(d)
    f = m.mtof(midi)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.05)
    return x * np.minimum(1, t / 0.003) * np.exp(-t / 0.16)


def pop(f=880.0):
    """Petit « pop » de carte : sinus qui glisse vers le haut, très court."""
    t = m.tps(0.09)
    ph = 2 * np.pi * np.cumsum(f * (1 + 0.8 * t / 0.09)) / SR
    return np.sin(ph) * np.exp(-t / 0.025) * np.minimum(1, t / 0.002)


def mixer(cle, mt, voix, avec_musique=True):
    duree = mt["duree"]
    n = m.N = int(round(SR * duree))
    accords, basse_n, nappe_n, arp_n = HARMONIE[cle]

    def accord(t):
        return accords[int(t // 2) % 4]

    bat, basse, pad, arp, fx = (m.stereo() for _ in range(5))
    vx = np.zeros(n)
    for t0, y in voix:
        i = int(t0 * SR)
        vx[i:i + len(y)] += y[:max(0, n - i)]
    if avec_musique:
        GC, FR, CH = m.grosse_caisse(), m.frappe(), m.charley()
        fin = duree - 0.6
        for b in range(int(duree / 0.5)):
            t = b * 0.5
            if t >= fin:
                break
            m.poser(bat, t, GC, 0.55)
            if b % 2 == 1:
                m.poser(bat, t, FR, 0.25, 0.05)
            for k in (1, 2, 3):
                m.poser(bat, t + k * 0.125, CH, 0.13 if k == 2 else 0.05, 0.25 if k == 2 else -0.3)
            m.poser(basse, t, m.note_basse(basse_n[accord(t)], 0.42), 0.38)
            notes = arp_n[accord(t)]
            for k in range(2):
                m.poser(arp, t + k * 0.25, pincee(notes[(b * 2 + k) % 4] + 12, 0.35), 0.08, 0.35 * (-1) ** k)
        t0 = 0.0
        while t0 < duree:
            m.poser(pad, t0, m.nappe(nappe_n[accord(t0)], min(2.0, duree - t0) + 0.2), 0.9)
            t0 += 2.0
    # bruitages : une coupe = un souffle et un pop ; la dernière scène (sondage) : petit carillon
    for i, s in enumerate(mt["scenes"]):
        if i:
            m.poser(fx, s["debut"] - 0.1, m.souffle(0.16, 0.08), 0.12)
        m.poser(fx, s["debut"] + 0.02, pop(760 + 60 * (i % 4)), 0.22, 0.2 * (-1) ** i)
        r = mt["repliques"][i]
        for k, dt in enumerate(bv.instants_sup(s["id"], r["debut"] - s["debut"], r["duree"])):
            m.poser(fx, s["debut"] + dt, pop(1050 + 90 * k), 0.18, -0.2 * (-1) ** k)
        for dt in bv.frappes(s["id"], r["debut"] - s["debut"], r["duree"]):   # mots-clés qui claquent à l'image
            m.poser(fx, s["debut"] + dt + 0.03, m.impact(0.55), 0.13)
    m.poser(fx, 0.0, m.impact(0.6), 0.3)
    dern = mt["scenes"][-1]["debut"]
    m.poser(fx, dern + 0.05, pincee(84, 0.6), 0.25)
    m.poser(fx, dern + 0.17, pincee(88, 0.6), 0.2)

    # compression de la musique par la voix (enveloppe lissée de la voix)
    envv = np.abs(vx)
    k = int(0.05 * SR)
    envv = np.convolve(envv, np.ones(k) / k, mode="same")
    envv /= max(1e-9, envv.max())
    duck = 1 - 0.72 * np.clip(envv * 4, 0, 1)
    duck = np.convolve(duck, np.ones(int(0.08 * SR)) / int(0.08 * SR), mode="same")
    musique = (bat * 0.8 + basse * 0.7 + pad * 0.9 + arp * 0.8) * duck
    ri_t = m.tps(1.0)
    ri = np.vstack([m.rng.standard_normal(len(ri_t)), m.rng.standard_normal(len(ri_t))]) * np.exp(-ri_t / 0.25)
    ri = np.vstack([m.filtre(ri[0], "lowpass", 6000), m.filtre(ri[1], "lowpass", 6000)])
    ri /= np.sqrt((ri ** 2).sum(axis=1, keepdims=True))
    envoi = pad * 0.3 + arp * 0.4 + fx * 0.3
    rev = np.vstack([fftconvolve(envoi[c], ri[c])[:n] for c in range(2)]) * duck
    # voix : passe-haut léger, au centre ; mesurée seule pour fixer l'équilibre voix / musique
    vx = m.filtre(vx, "highpass", 80)
    mesure = pyln.Meter(SR)
    v2 = np.vstack([vx, vx])
    gv = 10 ** ((-16 - mesure.integrated_loudness(v2.T)) / 20)
    v2 *= gv
    lit = musique * 1.0 + fx * 0.9 + rev * 0.4
    if avec_musique:
        lm = mesure.integrated_loudness((musique).T)
        lit = musique * 10 ** ((-29 - lm) / 20) + (fx * 0.9 + rev * 0.4) * 10 ** ((-29 - lm) / 20) * 2.2
    else:
        lf = mesure.integrated_loudness((fx + 1e-9).T) if np.abs(fx).max() > 0 else -70
        lit = fx * 10 ** ((-30 - lf) / 20)
    mix = v2 + lit
    mix = np.vstack([m.filtre(mix[c], "highpass", 32) for c in range(2)])
    fondu = np.ones(n)
    i0 = int((duree - 0.6) * SR)
    fondu[i0:] = np.linspace(1, 0, n - i0) ** 1.5
    return mix * fondu


def mastering(x, cible=-14.0, plafond=-2.4):
    mesure = pyln.Meter(SR)
    for _ in range(6):
        x = x * 10 ** ((cible - mesure.integrated_loudness(x.T)) / 20)
        x = m.limiteur(x, plafond)
        if abs(mesure.integrated_loudness(x.T) - cible) < 0.15:
            break
    tp = m.crete_vraie(x)
    if tp > plafond + 0.3:
        x *= 10 ** ((plafond + 0.3 - tp) / 20)
    return x


def main():
    cle = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "janvier"
    dossier = os.path.expanduser(sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else "~/voix-janvier/kk")
    version = sys.argv[sys.argv.index("--version") + 1] if "--version" in sys.argv else ""
    suffixe = f"_{version}" if version else ""
    mt, voix = minutage(cle, dossier)
    communs = os.path.join(ICI, "..", "_communs")
    os.makedirs(communs, exist_ok=True)
    mt["voix"] = os.path.basename(os.path.normpath(dossier))
    json.dump(mt, open(os.path.join(communs, f"minutage_{cle}{suffixe}.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    mesure = pyln.Meter(SR)
    for nom, avec in (("mix", True), ("voixseule", False)):
        x = mastering(mixer(cle, mt, voix, avec))
        sortie = os.path.join(communs, f"{nom}_{cle}{suffixe}.wav")
        sf.write(sortie, x.T, SR, subtype="PCM_24")
        print(f"{os.path.normpath(sortie)} : {x.shape[1] / SR:.2f} s · {mesure.integrated_loudness(x.T):.1f} LUFS · "
              f"crête vraie {m.crete_vraie(x):.2f} dBTP")


if __name__ == "__main__":
    main()
