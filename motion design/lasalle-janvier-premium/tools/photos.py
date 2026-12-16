"""Prépare les images des stories « Plus d'excuses » (janvier) et « Option Premium » à partir des sources hors dépôt.

Sources (~/janvier-sources, jamais dans le dépôt public) :
  photos/4R5A98xx_*.jpg   photos pro de la nouvelle salle (Drive, dossier « Photo site web », shooting d'octobre 2026),
                          aucune personne à l'image
  produits/fontaine-sans-logo.png, produits/m60-trois-quarts-hd.png   visuels détourés du fabricant (⚠ accord de la marque)
  posing/fond-posing.mp4  rendu 3D de salle de posing trouvé sur le Drive (mannequin, aucune personne réelle), 1080×1350, 3 s

Sorties dans _communs/ (ignorées par git) :
  img/photo-<nom>.jpg   1296×1536 (cadre photo 1080×1280 + marge pour la poussée lente), recadrage choisi à la main,
                        un peu désaturé et assombri pour la charte (sobre, pas de couleurs vives)
  img/fontaine.png, img/m60.png, img/logo-complet.png, img/posing.jpg (image fixe du rendu 3D pour la vignette)
  video/posing.mp4      carré 1080×1080, H.264, 30 i/s, sans son
Usage : python3 tools/photos.py
"""
import os
import shutil
import subprocess

from PIL import Image, ImageEnhance

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
MD = os.path.normpath(os.path.join(RACINE, ".."))
SOURCES = os.path.expanduser("~/janvier-sources")
IMG = os.path.join(RACINE, "_communs", "img")
VID = os.path.join(RACINE, "_communs", "video")

# nom de sortie : (fichier source, haut du recadrage en fraction de la hauteur)
PHOTOS = {
    "cardio": ("4R5A9836_cardio.jpg", 0.16),
    "halteres": ("4R5A9821_halteres.jpg", 0.12),
    "rack": ("4R5A9819_rack.jpg", 0.08),
    "smith": ("4R5A9814_smith.jpg", 0.08),
    "vestiaires": ("4R5A9831_vestiaires.jpg", 0.04),
    "hacksquat": ("4R5A9805_hacksquat.jpg", 0.16),
}
SORTIE = (1296, 1536)


def photo(nom, fic, haut):
    im = Image.open(os.path.join(SOURCES, "photos", fic)).convert("RGB")
    w, h = im.size
    ch = round(w * SORTIE[1] / SORTIE[0])
    y0 = max(0, min(h - ch, round(haut * h)))
    im = im.crop((0, y0, w, y0 + ch)).resize(SORTIE, Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.8)
    im = ImageEnhance.Brightness(im).enhance(0.84)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im.save(os.path.join(IMG, f"photo-{nom}.jpg"), quality=90)


def main():
    os.makedirs(IMG, exist_ok=True)
    os.makedirs(VID, exist_ok=True)
    for nom, (fic, haut) in PHOTOS.items():
        photo(nom, fic, haut)
    shutil.copy2(os.path.join(SOURCES, "produits", "fontaine-sans-logo.png"), os.path.join(IMG, "fontaine.png"))
    shutil.copy2(os.path.join(SOURCES, "produits", "m60-trois-quarts-hd.png"), os.path.join(IMG, "m60.png"))
    shutil.copy2(os.path.join(MD, "lasalle-fontaine", "_communs", "img", "logo-complet.png"), os.path.join(IMG, "logo-complet.png"))
    src = os.path.join(SOURCES, "posing", "fond-posing.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "crop=1080:1080:0:135,fps=30", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                    os.path.join(VID, "posing.mp4")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.2", "-i", src, "-vf", "crop=1080:1080:0:135",
                    "-frames:v", "1", "-q:v", "2", os.path.join(IMG, "posing.jpg")], check=True)
    print("Images et vidéo prêtes dans", os.path.join(RACINE, "_communs"))


if __name__ == "__main__":
    main()
