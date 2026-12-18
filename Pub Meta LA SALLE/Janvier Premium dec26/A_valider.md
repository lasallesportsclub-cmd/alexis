# Janvier à LA SALLE : « Plus d'excuses » et « Option Premium » (16/12/2026)

Deux vidéos 9:16 de 15 s, 30 i/s, en version musique (−14 LUFS) et en version bruitages seuls (−18 LUFS, pour poser une
musique de la Sound Collection dans Instagram). Contrôles : `controles/QC_janvier_premium.txt` (tous OK).

| Vidéo | Fichier | Accroche (image 0) | Fin |
|---|---|---|---|
| Plus d'excuses | LA_SALLE_Janvier_story_Plus_d_excuses_9x16.mp4 | « VOUS N'AVEZ PLUS D'EXCUSES. » sur la salle | Offre Premium de janvier, « ON VOUS ATTEND. » |
| Option Premium | LA_SALLE_Janvier_story_Option_Premium_9x16.mp4 | « 3 SERVICES EN PLUS. +2 € TTC/SEM. » | « À ACTIVER À L'ACCUEIL. » |

## Points à valider avant diffusion (⚠)

1. ⚠ **Dates de l'offre de janvier** : les vidéos disent « EN JANVIER » sans date de fin ni compte à rebours. Du 2 au
   31 janvier ? Si une date est fixée, on peut l'ajouter.
2. ⚠ **Pour qui est l'offre** : nouvelles inscriptions seulement, ou aussi les adhérents actuels sans l'option ?
   La mention dit « conditions à l'accueil ».
3. ⚠ **« Votre bilan 3D offert »** : c'est un passage sur la balance 3D (sans coach). À confirmer que c'est bien ce que
   l'on entend par bilan, et qu'il est compris dans les 4 semaines offertes.
4. ⚠ **« 200 places de parking »** : le parking est partagé (pas réservé aux membres). La formulation reste vraie, mais
   à confirmer.
5. ⚠ **« 1 200 m² équipés »** : le bail indique environ 1 232 m² bruts sur deux niveaux. Garder « 1 200 m² » ?
6. ⚠ **Salle de posing** : est-elle ouverte et équipée (miroirs, LED, logo) ? Si oui, une vraie vidéo de la salle
   remplacera le rendu 3D. Si non, écrire « BIENTÔT ».
7. ⚠ **Rendu 3D de posing** (fond-posing.mp4, trouvé sur le Drive) : origine et droits à confirmer. C'est un mannequin
   de synthèse, aucune personne réelle.
8. ⚠ **Accord de la marque** : visuels fabricant de la fontaine (sans logo) et de la Visbody M60 (le nom VISBODY est sur
   l'écran). De vraies photos des machines au club seraient préférables.
9. ⚠ **Photos de la salle** (shooting d'octobre) : contrat du photographe compatible avec un usage publicitaire payant ?
10. ⚠ **Durée** : 15 s. Pour une story, vous aviez demandé 10 à 12 s au maximum (17/11) ; ces versions conviennent au
    Reel. Une coupe à 12 s est possible pour la story.
11. ⚠ **Musique** : contrôlée par mesures seulement, à écouter.

## Versions voix off au format TikTok (16/12/2026, 21 h 20)

Sur le modèle de la vidéo ZAP envoyée par Mehdi : voix qui raconte, sous-titres qui s'allument mot à mot, cartes façon
widgets (verre sombre, accents or), chiffres qui défilent, question finale pour faire commenter. Fichiers :
`LA_SALLE_Janvier_reel_voix_Plus_d_excuses_9x16.mp4` (26,7 s) et `LA_SALLE_Janvier_reel_voix_Option_Premium_9x16.mp4`
(30,3 s), chacun aussi en version « sans musique » (voix et bruitages). Contrôles : `controles/QC_janvier_premium_voix.txt`.

12. ⚠ **Voix provisoire** (Kokoro, la seule voix française gratuite disponible ici). Les vidéos se recalent toutes
    seules sur une autre voix : déposer les répliques j1…j8 et p1…p8 (une par fichier) et relancer
    `son_voix.py`, `build_voix.py`, le rendu et `livrer_voix.py`.
    Pistes pour une voix plus humaine : ouvrir l'accès à huggingface.co (réglages de Claude, Capacités) pour utiliser
    Chatterbox, gratuit et sous licence MIT ; ElevenLabs avec un abonnement payant (licence commerciale) ; Google AI
    Studio comme en octobre ; ou une vraie voix enregistrée au téléphone par quelqu'un de l'équipe. Le compte Higgsfield
    relié n'a plus de crédits.
13. ⚠ **Cartes façon widgets** : ce sont des visuels, pas des écrans d'une vraie application ; elles ne montrent que des
    informations réelles (horaires, parking, prix, services), aucune donnée d'adhérent. Le « Lundi 4 janvier · Reprendre
    le sport » est un exemple de bonne résolution, pas un vrai agenda.
14. ⚠ **Durée** : 27 et 30 s, plus longues que la vidéo ZAP (20 s). Avec une voix plus rapide ou un texte raccourci,
    on peut descendre vers 20 s.
15. ⚠ **Halos lumineux du fond** : légers dégradés, demandés par ce format alors que la charte n'en prévoit pas.

16. ⚠ **Boissons de la fontaine** (demande du 16/12/2026, 22 h 25) : la vidéo Premium avec voix cite désormais les
    boissons (collagène, L-carnitine, multivitamines) au lieu des saveurs. Elle ne donne que leur nom, sans aucun effet
    ni promesse. Attention : dire à quoi elles servent (récupération, énergie, peau, perte de poids…) serait une
    allégation santé, encadrée par le règlement européen 1924/2006 ; pour le collagène et la L-carnitine, aucune
    allégation n'est autorisée. Ce choix s'écarte de la règle du skill de pub (« rien sur le collagène ni la
    L-carnitine ») : à confirmer, et à reporter dans le skill si c'est la nouvelle règle. La version texte (sans voix)
    parle toujours des saveurs.

## Voix Google AI Studio (18/12/2026)

Voix générées gratuitement dans Google AI Studio (modèle Gemini 3.8 Flash TTS, offre gratuite, compte LaSalle SportsClub,
aucune clé payante ni moyen de paiement reliés), une prise par vidéo, découpée en répliques par
`tools/decoupe_voix.py` :
- voix de femme chaleureuse : **Nika** (« Warm and approachable »), consigne de ton : voix off publicitaire souriante ;
- voix d'homme plus brute : **Algenib** (« Gravelly, lower pitch »), consigne : grave, un peu rauque, énergie de coach.
Quatre vidéos : `…_Plus_d_excuses_Femme`, `…_Plus_d_excuses_Homme`, `…_Option_Premium_Femme`, `…_Option_Premium_Homme`
(et leurs versions sans musique). Contrôles : `controles/QC_janvier_premium_voix_femme_homme.txt`.

17. ⚠ **Droits des voix** : selon les conditions de l'API Gemini, Google ne revendique pas la propriété du contenu
    généré et l'utilisateur est responsable de son usage ; elles ne prévoient aucune règle propre à la publicité. Rien
    n'interdit donc l'usage dans une pub, mais ce n'est pas une licence commerciale écrite noir sur blanc comme chez
    ElevenLabs en payant. À garder en tête.
18. ⚠ **Écoute** : vérifier la prononciation (« L-carnitine », « 3D », « Premium ») et le découpage des répliques
    (sous-titres calés sur la voix).

## Premier essai de voix off (demande du 16/12/2026, 20 h 57)

Essais livrés avec la voix française gratuite de Kokoro (ff_siwis, voix féminine, licence Apache-2.0 : usage commercial
sans crédit) : `Essai_voix_Kokoro_janvier.m4a` et `Essai_voix_Kokoro_premium.m4a`, environ 18 s chacun. Avec la voix,
les vidéos passent à environ 20 s et seront recalées sur les phrases.

Textes lus :

- Plus d'excuses : « Vous n'avez plus d'excuses. Pas le temps ? La salle est ouverte sept jours sur sept, de six heures
  à vingt-trois heures. Pas de parking ? Deux cents places vous attendent. Pas assez de machines ? Mille deux cents mètres
  carrés, équipés. Pas de suivi ? Votre corps, analysé en trois D. Et en janvier, avec l'option Premium, vos quatre
  premières semaines sont offertes, et votre bilan trois D aussi. On vous attend. »
- Option Premium : « L'option Premium, c'est trois services en plus, pour deux euros par semaine. La salle de posing,
  pour vos photos et vos vidéos. La fontaine à boisson sportive : cinq saveurs, une boisson toutes les trente minutes.
  Et la balance trois D, pour suivre votre composition corporelle, scan après scan. Sans engagement sur l'option.
  À activer à l'accueil. »

## Images écartées

- Les autres photos du dossier « Photo site web » : plus de 10 Mo chacune, au-delà de la limite de téléchargement.
- Les clips « fond-posing_<numéro>.mp4 » : vidéos de banque d'images, possiblement avec des personnes.
- Affiches « Rentrée Janvier » du 16/12 : déjà des visuels finis, pas des sources.
