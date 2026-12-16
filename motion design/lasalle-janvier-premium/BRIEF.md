---
workflow: general-video
flow: automation
storyboard: no
message: "Janvier à LA SALLE : vous n'avez plus d'excuses ; option Premium, 4 premières semaines et bilan 3D offerts ; ce que contient l'option Premium"
destination: reels et stories (9:16)
aspect: 1080x1920
language: fr
audience: "prospects et adhérents LA SALLE, 18+"
angle: promo
narration: "non (version texte) ; voix off à l'étude, essais Kokoro ff_siwis livrés le 16/12/2026"
---

## Intent

Demande du 16/12/2026, dans ses mots : « on présente la salle, on balance le truc de vous n'avez plus d'excuses, et
proposer à la fin, par exemple, votre bilan 3D vous est offert pour la prise […] de l'option premium […] avec les
4 premières semaines offertes. Et je pense qu'on peut faire même une deuxième vidéo où on explique qu'est-ce que comporte
l'option premium […] la salle de posing, […] la fontaine à boissons sportive et la balance 3D ».

Deux vidéos de 15 s, 30 i/s, 120 BPM, coupes franches, vouvoiement, charte « Le Trait Oblique » :

- **story-916-janvier**, « Plus d'excuses » : accroche sur trois vraies photos de la salle, quatre excuses balayées
  (temps, parking, machines, suivi), cassure « ET EN JANVIER, », offre Premium, carte finale « ON VOUS ATTEND. ».
- **story-916-premium**, « Option Premium » : « 3 SERVICES EN PLUS. +2 € TTC/SEM. », posing, fontaine à boisson
  sportive (cinq saveurs en rouleau), balance 3D, cassure « ET LE TOUT, », prix, carte finale « À ACTIVER À L'ACCUEIL. ».

## Assets (hors dépôt : ~/janvier-sources, préparés par tools/photos.py)

- Photos pro de la nouvelle salle, dossier Drive « Photo site web » (shooting d'octobre 2026), sans personne :
  4R5A9836 (cardio), 4R5A9819 (rack), 4R5A9821 (haltères), 4R5A9814 (smith), 4R5A9831 (vestiaires), 4R5A9805 (hack squat).
- Visuels détourés du fabricant : fontaine (sans logo) et Visbody M60, déjà employés pour l'option Premium.
- fond-posing.mp4 (Drive) : rendu 3D d'une salle de posing avec un mannequin, aucune personne réelle.
- Polices Barlow Condensed et DM Sans (OFL) et GSAP 3.14.2 depuis `_sources-premium/`, logo négatif depuis
  `lasalle-fontaine/_communs/img/`.
- Musiques : synthèse originale, graine fixe (`tools/musique.py janvier|premium`).

## Chaîne

`python3 tools/photos.py` → `python3 tools/build.py` → `python3 tools/musique.py janvier` (et `premium`, avec et sans
`--bruitages`) → `build.py` à nouveau (copie de la musique) → dans chaque projet
`npx --yes hyperframes@0.8.181 render --fps 30 --quality delivery -o renders/story.mp4` → `python3 tools/livrer.py`.

En session cloud : `HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome` (le téléchargement de Chrome Headless Shell est bloqué).
La scène s2 de « Option Premium » contient une vidéo : l'aperçu (snapshot) la cale mal dans le temps, donc le test SSIM
l'exclut et `livrer.py` compare à la place l'image du rendu à l'image source attendue.

## Règles appliquées

- Prix : « +2 € TTC/SEM. » toujours avec « soit 8 € toutes les 4 semaines, en plus de votre abonnement » ; « OFFERTES »
  toujours avec « puis 2 € TTC/sem. (8 € toutes les 4 sem.) » ; « sans engagement » toujours suivi de « sur l'option ».
- Aucune allégation sur les boissons (seulement les saveurs et « une boisson toutes les 30 minutes »).
- Aucun coach dans l'offre : le bilan 3D se fait sur la balance.
- Points non confirmés : `Pub Meta LA SALLE/Janvier Premium dec26/A_valider.md`.
