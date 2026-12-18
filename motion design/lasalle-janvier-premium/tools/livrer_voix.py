"""Livraison des versions « voix off » (format TikTok) : reel-voix-janvier et reel-voix-premium.

Comme tools/livrer.py : l'image du rendu reprise avec le son d'origine (_communs/mix_<vidéo>.wav, ou voixseule_<vidéo>.wav
pour la version sans musique), H.264 High CRF 16, BT.709, faststart ; contrôles de format, durée, poids, sonie, crête
vraie, check HyperFrames, aperçu = rendu (SSIM, hors scène vidéo de posing), textes des sous-titres, mots interdits,
tutoiement ; planche à 2 i/s avec les zones Reels et image 0.

Usage : python3 tools/livrer_voix.py [janvier|premium] [--versions=nika,algenib]   (sans argument : les deux ; après son_voix.py, build_voix.py et, dans chaque projet,
        npx --yes hyperframes@0.8.181 render --fps 30 --quality delivery -o renders/reel.mp4)
"""
import json
import os
import re
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import build_voix as bv  # noqa: E402
import livrer as L  # noqa: E402

NOMS = {"janvier": "LA_SALLE_Janvier_reel_voix_Plus_d_excuses", "premium": "LA_SALLE_Janvier_reel_voix_Option_Premium"}


def reel(cle, dvid, dctl, lignes, version=""):
    suffixe = f"_{version}" if version else ""
    projet = bv.PROJETS[cle] + (f"-{version}" if version else "")
    nom_base = NOMS[cle] + (f"_{version.capitalize()}" if version else "")
    mt = json.load(open(os.path.join(L.RACINE, "_communs", f"minutage_{cle}{suffixe}.json"), encoding="utf-8"))
    d = round(round(mt["duree"] * bv.FPS) / bv.FPS, 4)
    rendu = os.path.join(L.RACINE, projet, "renders", "reel.mp4")
    verif = L.check(projet)
    t_ecran = L.texte(projet)
    attendus = [s["st"] for s in bv.SCRIPTS[cle]]
    absents = L.manquants(attendus, t_ecran)
    interdits = L.trouves(t_ecran)
    video_sc = [(s["debut"], s["fin"]) for s, spec in zip(mt["scenes"], bv.SCRIPTS[cle]) if spec["carte"] == "posing"]
    instants = [round(s["fin"] - 0.15, 2) for s in mt["scenes"]] + [0.0]
    instants = [t for t in instants if not any(a <= t < b for a, b in video_sc)]
    with tempfile.TemporaryDirectory() as tmp:
        L.run(L.HF + ["snapshot", "--at", ",".join(f"{t:g}" for t in instants), "--no-end", "-o", tmp, "--timeout", "60000",
                      os.path.join(L.RACINE, projet)])
        apercus = sorted((f for f in os.listdir(tmp) if f.startswith("frame-") and f.endswith(".png")),
                         key=lambda f: int(f.split("-")[1]))
        for variante, wav in (("", "mix"), ("_sans_musique", "voixseule")):
            video = os.path.join(dvid, f"{nom_base}{variante}_9x16.mp4")
            remix = os.path.join(tmp, f"remix{variante}.mp4")
            L.run(["ffmpeg", "-hide_banner", "-y", "-i", rendu, "-i", os.path.join(L.RACINE, "_communs", f"{wav}_{cle}{suffixe}.wav"),
                   "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                   "-t", f"{d:g}", remix])
            L.encoder(remix, video, d)
            p, s = L.sonde(video)
            vi, a = s["video"], s["audio"]
            duree, taille = float(p["format"]["duration"]), int(p["format"]["size"]) / 1e6
            i, tp = L.master.controle(video)
            scores = [L.ssim(video, t, os.path.join(tmp, f)) for t, f in zip(instants, apercus)]
            lignes += L.ligne(os.path.basename(video), [
                (f"Format 1080×1920, H.264 High, yuv420p, {bv.FPS} i/s", vi["width"] == 1080 and vi["height"] == 1920
                 and vi["codec_name"] == "h264" and vi.get("profile") == "High" and vi["pix_fmt"] == "yuv420p"
                 and vi["r_frame_rate"] == f"{bv.FPS}/1"),
                (f"Durée {duree:.3f} s (attendu {d:g})", abs(duree - d) <= 0.1),
                (f"Poids {taille:.1f} Mo (≤ 40)", taille <= 40),
                ("faststart (moov avant mdat)", L.faststart(video)),
                (f"Audio AAC {a['sample_rate']} Hz, {a['channels']} canaux", a["codec_name"] == "aac" and a["sample_rate"] == "48000" and a["channels"] == 2),
                (f"Sonie {i:.1f} LUFS (−14 ± 0,5)", abs(i + 14) <= 0.5),
                (f"Crête vraie {tp:.1f} dBTP (≤ −1,5)", tp <= -1.5),
                ("Aperçu = rendu décodé (SSIM " + ", ".join(f"{x:.3f}" for x in scores) + " ≥ 0,97"
                 + (", hors scène vidéo de posing" if video_sc else "") + ")", len(scores) == len(instants) and min(scores) >= 0.97),
                (f"check HyperFrames passé, {verif[1]} ({projet})", verif[0]),
                ("Sous-titres présents" + (f" (absents : {absents})" if absents else ""), not absents),
                ("Aucun mot interdit ni tutoiement" + (f" (trouvés : {interdits})" if interdits else ""), not interdits),
            ])
    video = os.path.join(dvid, f"{nom_base}_9x16.mp4")
    cols = 12
    rangs = -(-int(d * 2) // cols)
    vf = ("fps=2,drawbox=x=0:y=0:w=1080:h=270:color=red@0.25:t=fill,drawbox=x=0:y=1250:w=1080:h=670:color=red@0.25:t=fill,"
          f"drawbox=x=950:y=900:w=130:h=1020:color=red@0.25:t=fill,scale=216:384,tile={cols}x{rangs}")
    L.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf", vf, "-frames:v", "1", "-q:v", "3",
           os.path.join(dctl, f"planche_voix_{cle}{suffixe}_2ips.jpg")])
    L.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-frames:v", "1", "-q:v", "2", os.path.join(dctl, f"image0_voix_{cle}{suffixe}.jpg")])


def main():
    dvid, dctl = (os.path.join(L.LIVRAISON, x) for x in ("videos", "controles"))
    os.makedirs(dvid, exist_ok=True)
    os.makedirs(dctl, exist_ok=True)
    lignes = []
    choix = [c for c in sys.argv[1:] if c in bv.SCRIPTS] or list(bv.SCRIPTS)
    versions = [a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--versions=")]
    versions = versions[0].split(",") if versions else [""]
    qc = os.path.join(dctl, "QC_janvier_premium_voix" + ("_" + "_".join(versions) if versions != [""] else "") + ".txt")
    if len(choix) < len(bv.SCRIPTS) and os.path.exists(qc):     # on ne refait qu'une vidéo : on garde le rapport des autres
        blocs = open(qc, encoding="utf-8").read().split("\n\n")
        lignes += [x for bl in blocs for x in (bl.split("\n") + [""]) if bl.startswith("==")
                   and not any(NOMS[c] in bl.split("\n")[0] for c in choix)]
    for cle in choix:
        for version in versions:
            reel(cle, dvid, dctl, lignes, version)
    lignes.append(("Voix provisoire (Kokoro ff_siwis). " if versions == [""] else
                   "Voix Google AI Studio (Gemini 3.8 Flash TTS, offre gratuite) : " + ", ".join(versions) + ". ")
                  + "Reste à valider : les points ⚠ de A_valider.md et l'écoute du mixage (contrôlé par mesures seulement).")
    open(qc, "w", encoding="utf-8").write("\n".join(lignes) + "\n")
    print("\n".join(lignes))


if __name__ == "__main__":
    main()
