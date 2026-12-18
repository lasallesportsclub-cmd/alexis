"""Découpe une voix off d'un seul tenant (Google AI Studio, une prise par vidéo) en répliques j1…j8 ou p1…p8.

La voix a été générée avec une « <long pause> » entre chaque réplique, mais les pauses à l'intérieur d'une réplique
(« Pas le temps ? … ») sont parfois presque aussi longues. On cherche donc, parmi les silences de plus de 0,22 s, les 7
coupures qui donnent des répliques dont la durée colle le mieux à la longueur de leur texte (nombre de syllabes
approché), en préférant les silences les plus longs. Le résultat est affiché pour contrôle (durée réelle / attendue).

Usage : python3 tools/decoupe_voix.py janvier|premium fichier.wav dossier_sortie
Les fichiers audio restent hors du dépôt (~/voix-janvier/…).
"""
import itertools
import os
import re
import sys

import numpy as np
import soundfile as sf

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import build_voix as bv  # noqa: E402


def syllabes(texte):
    t = texte.lower().replace("3d", "trois dé").replace("2 €", "deux euros")
    t = re.sub(r"[^a-zàâäéèêëîïôöùûüçœ]+", " ", t)
    return max(1, len(re.findall(r"[aeiouyàâäéèêëîïôöùûüœ]+", t)))


def silences(y, sr, mini=0.22):
    env = np.convolve(np.abs(y), np.ones(int(0.02 * sr)) / int(0.02 * sr), "same")
    seuil = 0.03 * env.max()
    sil = env < seuil
    runs, debut = [], None
    for i, v in enumerate(np.append(sil, False)):
        if v and debut is None:
            debut = i
        elif not v and debut is not None:
            if (i - debut) / sr >= mini and debut > 0 and i < len(y):
                runs.append((debut / sr, i / sr))
            debut = None
    return runs


def main():
    cle, src, sortie = sys.argv[1], sys.argv[2], os.path.expanduser(sys.argv[3])
    y, sr = sf.read(src, always_2d=True)
    y = y.mean(axis=1)
    textes = [s["st"] for s in bv.SCRIPTS[cle]]
    syl = np.array([syllabes(re.sub(r"&#?\w+;", " ", t)) for t in textes], dtype=float)
    cands = silences(y, sr)
    idx = np.where(np.abs(y) > 0.02 * np.abs(y).max())[0]
    t0, t1 = idx[0] / sr, idx[-1] / sr
    # pauses internes d'une réplique (« Stop. Vous… », « Pas le temps ? La salle… ») : environ 0,4 s chacune
    internes = np.array([len(re.findall(r"[.?!:…](?=\s+\S)", re.sub(r"&#?\w+;", " ", t))) for t in textes], dtype=float)
    parole = t1 - t0 - 7 * 0.6 - 0.4 * internes.sum()
    attendu = syl / syl.sum() * parole + 0.4 * internes
    meilleur = None
    for combo in itertools.combinations(range(len(cands)), len(textes) - 1):
        coupes = [cands[k] for k in combo]
        bornes = [t0] + [c for a, b in coupes for c in (a, b)] + [t1]
        durees = np.array([bornes[2 * i + 1] - bornes[2 * i] for i in range(len(textes))])
        cout = (((durees - attendu) / attendu) ** 2).sum() - 1.5 * sum(b - a for a, b in coupes)
        if meilleur is None or cout < meilleur[0]:
            meilleur = (cout, bornes, durees)
    _, bornes, durees = meilleur
    os.makedirs(sortie, exist_ok=True)
    for i, spec in enumerate(bv.SCRIPTS[cle]):
        a, b = bornes[2 * i], bornes[2 * i + 1]
        a, b = max(0, a - 0.04), min(len(y) / sr, b + 0.08)
        sf.write(os.path.join(sortie, f"{spec['id']}.wav"), y[int(a * sr):int(b * sr)], sr, subtype="PCM_16")
        print(f"{spec['id']} {a:6.2f}–{b:6.2f} s  durée {b - a:4.2f} s (attendu ≈ {attendu[i]:.2f})  {textes[i][:60]}")


if __name__ == "__main__":
    main()
