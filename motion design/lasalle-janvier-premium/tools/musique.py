"""Musiques originales des stories de janvier LA SALLE : 15 s, 120 BPM, une par vidéo.

Synthèse pure, graine fixe, aucun échantillon, aucun morceau sous droits, pas de MusicGen. Instruments repris de
lecube-chrono/tools/musique.py (batterie, basse, nappe, impacts, souffles, montée) ; corde pincée et carillon comme
lasalle-carte-cadeau/tools/musique.py. Calées sur les repères de tools/build.py (VIDEOS et T) :

  janvier (ré mineur, sombre et tendu, qui s'ouvre sur l'offre)
    0 s         impact et crash à l'image 0 ; à 1 s et 2 s, coupes de photo : impact court
    excuses     coupe : impact ; le trait barre la question : souffle ; la réponse : frappe et note pincée qui monte
    9–9,5 s     montée, puis 9,5–10 s cassure : musique coupée sous « ET EN JANVIER, »
    10 s        reprise ; « OFFERTES. » : impact, crash, carillon ; « + VOTRE BILAN 3D OFFERT. » : impact
    12,5 s      carte finale : impact ; « ATTEND. » : impact ; fondu sur la dernière demi-seconde
  premium (fa majeur, plus clair)
    0 s         impact et crash ; les trois vignettes s'allument sur les temps : trois notes pincées
    services    coupe : impact et note ; saveurs de la fontaine : petites notes en rouleau
    8,5–9 s     montée, puis 9–9,5 s cassure ; 9,5 s « +2 € » : impact, crash, carillon
    12 s        carte finale : impact ; « À L'ACCUEIL. » : impact ; fondu final

Usage : python3 tools/musique.py janvier|premium [--bruitages]
Écrit _communs/musique_<vidéo>.wav (−14 LUFS) ou, avec --bruitages, _communs/bruitages_<vidéo>.wav (−18 LUFS, sans
batterie, basse, nappe ni arpège). Fichiers non suivis par git : graine fixe, on les régénère à l'identique.
"""
import importlib.util
import os
import sys

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import fftconvolve

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import build  # noqa: E402  (repères)

_spec = importlib.util.spec_from_file_location(
    "musique_chrono", os.path.join(ICI, "..", "..", "lecube-chrono", "tools", "musique.py"))
m = importlib.util.module_from_spec(_spec)               # instruments, mise en place, limiteur (48 kHz)
_spec.loader.exec_module(m)

SR = m.SR
TEMPS, DC = 0.5, 0.125
HARMONIE = {
    "janvier": {"accords": ["Dm", "Bb", "F", "C"],
                "nappe": {"Dm": [50, 57, 62, 65], "Bb": [50, 53, 58, 62], "F": [48, 53, 57, 60], "C": [48, 52, 55, 60]},
                "basse": {"Dm": 38, "Bb": 34, "F": 41, "C": 36},
                "arpege": {"Dm": [62, 65, 69, 74], "Bb": [62, 65, 70, 74], "F": [60, 65, 69, 72], "C": [60, 64, 67, 72]},
                "final": "Dm"},
    "premium": {"accords": ["F", "C", "Dm", "Bb"],
                "nappe": {"F": [53, 57, 60, 65], "C": [52, 55, 60, 64], "Dm": [50, 57, 62, 65], "Bb": [50, 53, 58, 62]},
                "basse": {"F": 41, "C": 36, "Dm": 38, "Bb": 34},
                "arpege": {"F": [65, 69, 72, 77], "C": [64, 67, 72, 76], "Dm": [62, 65, 69, 74], "Bb": [62, 65, 70, 74]},
                "final": "F"},
}


def pincee(midi, d=0.42):
    """Corde pincée douce : deux sinus, attaque nette, longue décroissance."""
    t = m.tps(d)
    f = m.mtof(midi)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.05)
    return x * np.minimum(1, t / 0.003) * np.exp(-t / 0.16)


def carillon(f1=1318.5, f2=1760.0):
    """Deux notes cristallines."""
    t = m.tps(0.9)
    x = np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.25)
    t2 = m.tps(0.78)
    y = np.zeros_like(x)
    y[int(0.12 * SR):int(0.12 * SR) + len(t2)] = (np.sin(2 * np.pi * f2 * t2) + 0.3 * np.sin(2 * np.pi * 2 * f2 * t2)) * np.exp(-t2 / 0.3)
    return (x + y) * np.minimum(1, np.arange(len(x)) / SR / 0.003)


def reperes(cle, fx):
    t = build.T[cle]
    scenes = build.VIDEOS[cle]["scenes"]
    cass = build.VIDEOS[cle]["cassure"]
    m.poser(fx, 0.0, m.impact(0.9), 0.55)
    m.poser(fx, 0.0, m.crash(1.2), 0.3)
    for _, debut, _ in scenes[1:]:                        # coupes franches
        if abs(debut - cass[0]) < 1e-6:
            continue
        m.poser(fx, debut, m.impact(0.5), 0.3)
        m.poser(fx, debut - 0.12, m.souffle(0.2, 0.1), 0.14)
    m.poser(fx, cass[0] - 0.5, m.monte(0.5), 0.3)         # montée vers la cassure
    m.poser(fx, cass[1], m.impact(0.8), 0.5)              # reprise
    if cle == "janvier":
        for tp in t["photos"]:
            m.poser(fx, tp, m.impact(0.3), 0.2)
            m.poser(fx, tp, m.frappe(), 0.12)
        for i, te in enumerate(t["excuses"]):
            m.poser(fx, te + build.BARRE - 0.03, m.souffle(0.22, 0.1), 0.22)
            m.poser(fx, te + build.REPONSE, m.impact(0.35), 0.3)
            m.poser(fx, te + build.REPONSE, pincee(74 + [0, 3, 5, 10][i], 0.45), 0.3, 0.3 * (-1) ** i)
        m.poser(fx, t["offertes"], m.impact(1.0), 0.7)
        m.poser(fx, t["offertes"], m.crash(1.3), 0.4)
        m.poser(fx, t["offertes"] + 0.05, carillon(), 0.22)
        m.poser(fx, t["offert"], m.impact(0.6), 0.45)
        m.poser(fx, t["offert"] + 0.05, carillon(1174.7, 1568.0), 0.16)
        m.poser(fx, t["attend"], m.impact(0.6), 0.35)
    else:
        for k, tv in enumerate(t["vignettes"]):
            m.poser(fx, tv, pincee(77 + [0, 4, 7][k], 0.4), 0.3, 0.3 * (k - 1))
            m.poser(fx, tv, m.impact(0.25), 0.12)
        for k, ts in enumerate(t["saveurs"]):
            m.poser(fx, ts, pincee(81 + [0, 2, 4, 7][k], 0.25), 0.2, 0.35 * (-1) ** k)
        m.poser(fx, t["prix"], m.impact(1.0), 0.7)
        m.poser(fx, t["prix"], m.crash(1.3), 0.4)
        m.poser(fx, t["prix"] + 0.05, carillon(1396.9, 1760.0), 0.22)
        m.poser(fx, t["engagement"], m.impact(0.4), 0.3)
        m.poser(fx, t["accueil"], m.impact(0.6), 0.35)
    duree = build.VIDEOS[cle]["duree"]
    m.poser(fx, duree - 0.5, m.crash(0.6), 0.2)


def arranger(cle, bruitages=False):
    h = HARMONIE[cle]
    duree = build.VIDEOS[cle]["duree"]
    cass = build.VIDEOS[cle]["cassure"]
    n = m.N

    def accord(t):
        return h["accords"][int(t // 2) % 4] if t < duree - 2.5 else h["final"]

    bat, basse, pad, arp, fx = (m.stereo() for _ in range(5))
    GC, FR, CH = m.grosse_caisse(), m.frappe(), m.charley()
    fin = duree - 0.5
    coups = []
    for b in range(int(duree / TEMPS)):
        t = b * TEMPS
        if cass[0] - 1e-9 <= t < cass[1] - 1e-9 or t >= fin:
            continue
        m.poser(bat, t, GC, 0.8)
        coups.append(t)
        if b % 2 == 1:
            m.poser(bat, t, FR, 0.36, 0.05)
        for k in (1, 2, 3):
            m.poser(bat, t + k * DC, CH, 0.18 if k == 2 else 0.07, 0.25 if k == 2 else -0.3)
        m.poser(basse, t, m.note_basse(h["basse"][accord(t)], 0.42), 0.45)
        if t >= 0.0 and not (cle == "janvier" and t < 2.5):   # « Plus d'excuses » : l'arpège entre avec les excuses
            notes = h["arpege"][accord(t)]
            for k in range(2):
                m.poser(arp, t + k * TEMPS / 2, pincee(notes[(b * 2 + k) % 4] + 12, 0.35), 0.1, 0.35 * (-1) ** k)
    t0 = 0.0
    while t0 < duree:
        t1 = min(duree, t0 + 2.0)
        if t0 < cass[0] < t1 or t0 < cass[1] < t1:
            if t0 < cass[0]:
                m.poser(pad, t0, m.nappe(h["nappe"][accord(t0)], cass[0] - t0 + 0.1), 1.1)
            if cass[1] < t1:
                m.poser(pad, cass[1], m.nappe(h["nappe"][accord(cass[1])], t1 - cass[1] + 0.2), 1.2)
        else:
            m.poser(pad, t0, m.nappe(h["nappe"][accord(t0)], t1 - t0 + 0.2), 1.1)
        t0 = t1
    reperes(cle, fx)

    respire = np.ones(n)
    for tc in coups:
        i = int(tc * SR)
        k = min(n - i, int(0.22 * SR))
        respire[i:i + k] = np.minimum(respire[i:i + k], 1 - 0.5 * np.exp(-np.arange(k) / SR / 0.07))
    for buf in (basse, pad, arp):
        buf *= respire
    if bruitages:
        for buf in (bat, basse, pad, arp):
            buf[:] = 0
    ri_t = m.tps(1.2)
    ri = np.vstack([m.rng.standard_normal(len(ri_t)), m.rng.standard_normal(len(ri_t))]) * np.exp(-ri_t / 0.3)
    ri = np.vstack([m.filtre(ri[0], "lowpass", 6000), m.filtre(ri[1], "lowpass", 6000)])
    ri /= np.sqrt((ri ** 2).sum(axis=1, keepdims=True))
    envoi = pad * 0.3 + arp * 0.4 + fx * 0.25 + bat * 0.05
    rev = np.vstack([fftconvolve(envoi[k], ri[k])[:n] for k in range(2)])
    mix = bat * 0.9 + basse * 0.7 + pad * 1.0 + arp * 0.9 + fx * 0.9 + rev * 0.5
    mix = np.vstack([m.filtre(mix[k], "highpass", 32) for k in range(2)])
    fondu = np.ones(n)
    i0 = int((duree - 0.5) * SR)
    fondu[i0:] = np.linspace(1, 0, n - i0) ** 1.5
    return mix * fondu


def main():
    cle = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "janvier"
    if cle not in build.VIDEOS:
        sys.exit(f"Vidéo inconnue : {cle} (janvier ou premium)")
    bruitages = "--bruitages" in sys.argv
    m.N = int(round(SR * build.VIDEOS[cle]["duree"]))
    cible, plafond = (-18.0, -3.6) if bruitages else (-14.0, -2.4)   # chocs brefs : l'AAC fait déborder la crête
    mesure = pyln.Meter(SR)
    x = arranger(cle, bruitages)
    for _ in range(6):
        x *= 10 ** ((cible - mesure.integrated_loudness(x.T)) / 20)
        x = m.limiteur(x, plafond)
        if abs(mesure.integrated_loudness(x.T) - cible) < 0.15:
            break
    tp = m.crete_vraie(x)
    if tp > plafond + 0.3:
        x *= 10 ** ((plafond + 0.3 - tp) / 20)
    os.makedirs(os.path.join(ICI, "..", "_communs"), exist_ok=True)
    sortie = os.path.join(ICI, "..", "_communs", f"{'bruitages' if bruitages else 'musique'}_{cle}.wav")
    sf.write(sortie, x.T, SR, subtype="PCM_24")
    print(f"{os.path.normpath(sortie)} : {x.shape[1] / SR:.3f} s · {mesure.integrated_loudness(x.T):.1f} LUFS · "
          f"crête vraie {m.crete_vraie(x):.2f} dBTP")


if __name__ == "__main__":
    main()
