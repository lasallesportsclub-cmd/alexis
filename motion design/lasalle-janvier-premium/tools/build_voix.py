"""Versions « voix off » des deux vidéos de janvier, au format TikTok montré par Mehdi le 16/12/2026 (vidéo ZAP) :
une voix qui raconte, des sous-titres en haut qui s'allument mot à mot avec la voix, des cartes façon widgets
(verre sombre, accents or), des chiffres qui défilent, le produit qui flotte, une fin en question pour faire commenter.

Adapté à la charte de LA SALLE : noir, blanc cassé, or, Barlow Condensed et DM Sans, « + » or de l'option, vouvoiement.
Fond : deux halos très doux (or et gris) qui dérivent lentement, demandés par ce format. Les cartes ne montrent que des
informations réelles (horaires, parking, prix, services), jamais de donnée d'adhérent ni d'écran d'application.

Le minutage vient de la voix : tools/son_voix.py écrit _communs/minutage_<vidéo>.json (une scène par réplique, la coupe
tombe 0,12 s avant la voix) ; ce script en tire les scènes, le défilement des sous-titres et l'arrivée des cartes.

Usage : python3 tools/son_voix.py janvier ; python3 tools/son_voix.py premium ; python3 tools/build_voix.py
Projets : reel-voix-janvier/, reel-voix-premium/ (assets recopiés, ignorés par git).
"""
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import build as b  # noqa: E402  (polices, CSS de base, « + » or, logo)

RACINE, MD, FPS = b.RACINE, b.MD, b.FPS
PROJETS = {"janvier": "reel-voix-janvier", "premium": "reel-voix-premium"}

# ---------------------------------------------------------------- textes : ce que dit la voix, ce qu'affichent les sous-titres
# or : mots du sous-titre qui s'allument en or ; carte : le visuel de la scène
SCRIPTS = {
    "janvier": [
        {"id": "j1", "voix": "Vous aviez dit : en janvier, je m'y remets ?",
         "st": "Vous aviez dit : « En janvier, je m’y remets » ?", "or": ["janvier,"], "carte": "calendrier"},
        {"id": "j2", "voix": "Stop. Vous n'avez plus d'excuses.",
         "st": "Stop. Vous n’avez plus d’excuses.", "or": ["Stop.", "d’excuses."], "carte": "stop"},
        {"id": "j3", "voix": "Pas le temps ? La salle est ouverte tous les jours, de six heures à vingt-trois heures.",
         "st": "Pas le temps ? La salle est ouverte tous les jours, de 6 h à 23 h.", "or": ["6", "23"], "carte": "horloge"},
        {"id": "j4", "voix": "Pas de place pour vous garer ? Deux cents places de parking.",
         "st": "Pas de place pour vous garer ? 200 places de parking.", "or": ["200"], "carte": "parking"},
        {"id": "j5", "voix": "Et pour enfin voir vos progrès : votre corps, analysé en trois D.",
         "st": "Et pour enfin voir vos progrès : votre corps, analysé en 3D.", "or": ["3D."], "carte": "analyse"},
        {"id": "j6", "voix": "En janvier, avec l'option Premium, vos quatre premières semaines sont offertes.",
         "st": "En janvier, avec l’option Premium, vos 4 premières semaines sont offertes.", "or": ["offertes."],
         "carte": "offre"},
        {"id": "j7", "voix": "Et votre bilan trois D aussi.",
         "st": "Et votre bilan 3D aussi.", "or": ["3D"], "carte": "bilan"},
        {"id": "j8", "voix": "Alors, plutôt six heures du matin, ou vingt-deux heures ? Dites-le en commentaire.",
         "st": "Alors, plutôt 6 h du matin, ou 22 h ? Dites-le en commentaire.", "or": ["commentaire."],
         "carte": "sondage_j"},
    ],
    "premium": [
        {"id": "p1", "voix": "Deux euros par semaine… ça vous paie quoi ?",
         "st": "2 € par semaine… ça vous paie quoi ?", "or": ["2", "€"], "carte": "budget"},
        {"id": "p2", "voix": "Un café à emporter. Ou l'option Premium.",
         "st": "Un café à emporter. Ou l’option Premium.", "or": ["Premium."], "carte": "duel"},
        {"id": "p3", "voix": "La salle de posing, pour vos photos et vos vidéos.",
         "st": "La salle de posing, pour vos photos et vos vidéos.", "or": ["posing,"], "carte": "posing"},
        {"id": "p4", "voix": "La fontaine à boisson sportive : cinq saveurs, une boisson toutes les trente minutes.",
         "st": "La fontaine à boisson sportive : 5 saveurs, une boisson toutes les 30 minutes.", "or": ["5", "saveurs,"],
         "carte": "fontaine"},
        {"id": "p5", "voix": "Et la balance trois D, pour suivre votre composition corporelle, scan après scan.",
         "st": "Et la balance 3D, pour suivre votre composition corporelle, scan après scan.", "or": ["3D,"],
         "carte": "balance"},
        {"id": "p6", "voix": "Le tout, sans engagement sur l'option.",
         "st": "Le tout, sans engagement sur l’option.", "or": ["sans", "engagement"], "carte": "engagement"},
        {"id": "p7", "voix": "Et en janvier, les quatre premières semaines sont offertes.",
         "st": "Et en janvier, les 4 premières semaines sont offertes.", "or": ["offertes."], "carte": "offre"},
        {"id": "p8", "voix": "Alors : team posing, team fontaine ou team balance ? Dites-le en commentaire.",
         "st": "Alors : team posing, team fontaine ou team balance ? Dites-le en commentaire.", "or": ["commentaire."],
         "carte": "sondage_p"},
    ],
}
# instants (s après le début de la scène) des cartes secondaires, pour les bruitages de tools/son_voix.py
CARTES_SUP = {"j2": [0.15], "j7": [0.35], "p2": [1.2], "p4": [0.6, 0.9, 1.2, 1.5, 1.8], "p6": [0.45]}
QUALIF_OFFRE = b.QUALIF_OFFRE
MENTION_J = b.MENTION_J
MENTION_P = ("Option en plus de l’abonnement LA&nbsp;SALLE&nbsp;: 2&nbsp;€ TTC/sem., soit 8&nbsp;€ toutes les "
             "4&nbsp;semaines. Sans engagement sur l’option.")

CSS = b.CSS + """
.fr .carte { position: absolute; background: rgba(30,30,30,.82); border: 2px solid rgba(244,241,236,.14); border-radius: 44px; overflow: hidden; }
.fr .carte.or { border-color: #B8A07E; }
.fr .etiq { font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 28px; letter-spacing: .14em; text-transform: uppercase; color: #B8A07E; white-space: nowrap; line-height: 1; }
.fr .puce { display: inline-flex; align-items: center; gap: 12px; padding: 14px 28px; border-radius: 999px; background: rgba(244,241,236,.12); font-family: "DM Sans", sans-serif; font-weight: 700; font-size: 32px; color: #F4F1EC; white-space: nowrap; line-height: 1; }
.fr .puce.or { background: #B8A07E; color: #0D0D0D; }
.fr .st { font-family: "DM Sans", sans-serif; font-weight: 700; font-size: 60px; line-height: 1.14; letter-spacing: -.015em; }
.fr .st .w { color: rgba(244,241,236,.45); }
.fr .st .w.g { color: rgba(184,160,126,.6); }
.fr .coche { width: 46px; height: 46px; border-radius: 12px; border: 4px solid rgba(244,241,236,.5); flex: none; }
.fr .ok { width: 64px; height: 64px; border-radius: 50%; background: #B8A07E; position: relative; flex: none; }
.fr .ok::after { content: ""; position: absolute; left: 20px; top: 12px; width: 16px; height: 30px; border: solid #0D0D0D; border-width: 0 8px 8px 0; transform: rotate(45deg); }
.fr .photo-r { border-radius: 44px; overflow: hidden; background: #222; }
.fr .photo-r img { display: block; width: 100%; height: 100%; object-fit: cover; }
.fr .barre-fond { height: 18px; border-radius: 9px; background: rgba(244,241,236,.14); overflow: hidden; }
.fr .barre-or { height: 100%; width: 100%; background: #B8A07E; transform-origin: left center; }
"""

FOND_INDEX = """
#bg { position: absolute; inset: 0; background: #0D0D0D; overflow: hidden; }
#bg .halo { position: absolute; border-radius: 50%; }
#bg::after { content: ""; position: absolute; inset: 0; opacity: .6; mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n' color-interpolation-filters='sRGB'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
"""


def composition(cid, duree, corps, script, chrono=True):
    attrs = (f'class="fr clip" data-start="0" data-duration="{duree:g}" data-track-index="0"' if chrono else 'class="fr"')
    return f"""<!doctype html>
<html lang="fr">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template id="{cid}-template">
      <style>
{CSS}
        #{cid}-root {{ position: absolute; inset: 0; }}
      </style>
      <div id="{cid}-root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{duree:g}">
        <div id="{cid}-scene" {attrs} style="width:1080px;height:1920px">
{corps}
        </div>
      </div>
      <script>
        const tl = gsap.timeline({{ paused: true }});
{script}
        window.__timelines["{cid}"] = tl;
      </script>
    </template>
  </body>
</html>
"""


# ---------------------------------------------------------------- sous-titres qui s'allument mot à mot
def sous_titres(cid, texte, ors, t0, d):
    mots = texte.split(" ")
    poids = [max(2, len(re.sub(r"[^\wÀ-ÿ€]", "", w))) + (3 if re.search(r"[,.?:;…»]$", w) else 0) for w in mots]
    total = sum(poids)
    html, js, cum = [], [], 0
    for i, w in enumerate(mots):
        g = w in ors
        html.append(f'<span id="{cid}-w{i}" class="w{" g" if g else ""}">{w}</span>')
        t = t0 + 0.92 * d * cum / total
        cum += poids[i]
        js.append(f'        tl.to("#{cid}-w{i}", {{ color: "{"#B8A07E" if g else "#F4F1EC"}", duration: 0.08, ease: "none" }}, {t:.3f});\n')
    return (f'<div class="a st" style="left:96px;top:300px;width:888px">{" ".join(html)}</div>', "".join(js))


def entree(sel, t, d=0.45, de="scale: 0.86, y: 50, opacity: 0", ease="back.out(1.5)"):
    return (f'        tl.fromTo("{sel}", {{ {de} }}, {{ scale: 1, y: 0, x: 0, opacity: 1, rotation: 0, duration: {d}, '
            f'ease: "{ease}" }}, {t:.3f});\n')


def flotte(sel, debut, duree, dy=-12):
    return f'        tl.to("{sel}", {{ y: {dy}, duration: {max(0.3, duree):.3f}, ease: "sine.inOut" }}, {debut:.3f});\n'


def compteur(cid, sel_id, de, a, t, d=0.6, fmt="entier"):
    f = {"entier": 'Math.round(o.v).toLocaleString("fr-FR")',
         "heure": 'String(Math.round(o.v)).padStart(2, "0") + ":00"',
         "euro": '(Math.round(o.v * 100) / 100).toFixed(2).replace(".", ",")'}[fmt]
    return (f'        {{ const o = {{ v: {de} }}; const e = document.querySelector("#{sel_id}");\n'
            f'          tl.to(o, {{ v: {a}, duration: {d}, ease: "power2.out", onUpdate: () => {{ e.textContent = {f}; }} }}, {t:.3f}); }}\n')


def carte_offre(cid, top=600, allume=False):
    return f"""<div id="{cid}-offre" class="carte or" style="left:90px;top:{top}px;width:900px;padding:44px 52px 40px">
  <div style="display:flex;align-items:center;gap:18px"><span class="puce or">Janvier</span>{b.plus(40)}<span class="etiq">Option Premium</span></div>
  <div class="t9" style="font-size:90px;margin-top:30px">4 premières semaines</div>
  <div id="{cid}-off" class="t9" style="font-size:176px;margin-top:4px;color:{"#B8A07E" if allume else "rgba(184,160,126,0.3)"}">Offertes.</div>
  <p class="corps" style="font-size:36px;margin-top:14px;white-space:nowrap">{QUALIF_OFFRE}</p>
</div>"""


def mention(cid, texte, top, taille=34):
    return (f'<p id="{cid}-mention" class="a mention" style="left:108px;top:{top}px;width:864px;padding:18px 28px;'
            f'font-size:{taille}px;text-align:center">{texte}</p>')


# ---------------------------------------------------------------- cartes
def visuel(carte, cid, D, t0, d, premiere):
    """Renvoie (html, js) du visuel d'une scène. t0, d : début et durée de la réplique dans la scène."""
    e = (lambda sel, t=0.0, **k: "") if premiere else (lambda sel, t=0.0, **k: entree(sel, t, **k))
    tm = t0 + d / 2
    if carte == "calendrier":
        h = f"""
<div id="{cid}-ph" class="a photo-r" style="left:420px;top:620px;width:600px;height:640px;transform:rotate(4deg)"><img src="assets/img/photo-halteres.jpg" alt=""></div>
<div id="{cid}-cal" class="carte" style="left:70px;top:700px;width:580px;padding:40px 44px">
  <div style="display:flex;justify-content:space-between"><span class="etiq">Janvier 2027</span><span class="etiq" style="color:rgba(244,241,236,.6)">Rappel</span></div>
  <div class="t9" style="font-size:132px;margin-top:22px">Lundi 4</div>
  <div style="display:flex;align-items:center;gap:22px;margin-top:26px"><div id="{cid}-coche" class="coche"></div><span class="corps" style="font-size:40px">Reprendre le sport</span></div>
  <p class="corps" style="font-size:30px;margin-top:16px;color:rgba(244,241,236,.6)">07:00 · tous les lundis</p>
</div>"""
        j = (e(f"#{cid}-cal") + e(f"#{cid}-ph", 0.1) + flotte(f"#{cid}-cal", 0.5, D - 0.5)
             + f'        tl.fromTo("#{cid}-ph", {{ rotation: 4 }}, {{ rotation: 2, duration: {D:.3f}, ease: "none" }}, 0);\n'
             + f'        tl.to("#{cid}-coche", {{ borderColor: "#B8A07E", duration: 0.15, repeat: 3, yoyo: true }}, {tm:.3f});\n')
        return h, j
    if carte == "stop":
        h = f"""
<div id="{cid}-cal" class="carte" data-layout-allow-overlap data-layout-allow-occlusion style="left:70px;top:700px;width:580px;padding:40px 44px;opacity:.45">
  <div style="display:flex;justify-content:space-between"><span class="etiq">Janvier 2027</span><span class="etiq" style="color:rgba(244,241,236,.6)">Rappel</span></div>
  <div class="t9" style="font-size:132px;margin-top:22px">Lundi 4</div>
  <div style="display:flex;align-items:center;gap:22px;margin-top:26px"><div class="coche"></div><span class="corps" style="font-size:40px">Reprendre le sport</span></div>
  <p class="corps" style="font-size:30px;margin-top:16px;color:rgba(244,241,236,.6)">07:00 · tous les lundis</p>
</div>
<div id="{cid}-stop" class="a" data-layout-allow-overlap style="left:410px;top:640px;width:520px;height:520px;background:#B8A07E;clip-path:polygon(29.3% 0,70.7% 0,100% 29.3%,100% 70.7%,70.7% 100%,29.3% 100%,0 70.7%,0 29.3%);display:flex;align-items:center;justify-content:center">
  <div class="t9" style="font-size:210px;color:#0D0D0D">Stop</div>
</div>"""
        j = (f'        tl.fromTo("#{cid}-cal", {{ x: 0 }}, {{ x: -14, duration: 0.06, repeat: 5, yoyo: true, ease: "none" }}, {t0 + 0.05:.3f});\n'
             + entree(f"#{cid}-stop", t0 + 0.0, 0.4, "scale: 1.8, rotation: -24, opacity: 0", "back.out(2.2)")
             + f'        tl.to("#{cid}-stop", {{ rotation: -8, duration: 0.3, ease: "power2.out" }}, {t0 + 0.4:.3f});\n')
        return h, j
    if carte == "horloge":
        h = f"""
<div id="{cid}-ph" class="a photo-r" style="left:70px;top:600px;width:940px;height:520px"><img src="assets/img/photo-cardio.jpg" alt="" style="object-position:50% 40%"></div>
<div id="{cid}-h" class="carte" style="left:330px;top:880px;width:690px;padding:36px 44px">
  <div style="display:flex;justify-content:space-between;align-items:center"><span class="etiq">Horaires</span><span class="puce or">7j/7</span></div>
  <div class="t9 num" style="font-size:104px;margin-top:18px"><span id="{cid}-a">06:00</span> – <span id="{cid}-b" class="or">23:00</span></div>
</div>"""
        j = (e(f"#{cid}-ph") + entree(f"#{cid}-h", 0.2) + flotte(f"#{cid}-h", 0.7, D - 0.7)
             + compteur(cid, f"{cid}-a", 0, 6, 0.3, 0.7, "heure")
             + compteur(cid, f"{cid}-b", 0, 23, 0.45, 0.9, "heure"))
        return h, j
    if carte == "parking":
        h = f"""
<div id="{cid}-p" class="carte" style="left:140px;top:640px;width:800px;padding:44px 52px">
  <div style="display:flex;align-items:center;gap:30px">
    <div style="width:150px;height:150px;border-radius:32px;background:#B8A07E;display:flex;align-items:center;justify-content:center"><span class="t9" style="font-size:124px;color:#0D0D0D">P</span></div>
    <div><div class="etiq">Parking</div><p class="corps" style="font-size:34px;margin-top:12px;color:rgba(244,241,236,.7)">Urban Valley · Conflans</p></div>
  </div>
  <div style="display:flex;align-items:baseline;gap:22px;margin-top:30px"><span id="{cid}-n" class="t9 or num" style="font-size:250px">200</span><span class="t8" style="font-size:84px">places</span></div>
</div>"""
        j = e(f"#{cid}-p") + flotte(f"#{cid}-p", 0.5, D - 0.5) + compteur(cid, f"{cid}-n", 0, 200, 0.25, 1.0)
        return h, j
    if carte == "analyse":
        h = f"""
<div id="{cid}-m" class="a" style="left:60px;top:590px;width:400px"><img src="assets/img/m60.png" alt="" style="display:block;width:400px"></div>
<div id="{cid}-c" class="carte" style="left:440px;top:760px;width:580px;padding:40px 44px">
  <div class="etiq">Balance 3D</div>
  <p class="corps" style="font-size:42px;margin-top:16px">Composition<br>corporelle</p>
  <div class="barre-fond" style="margin-top:30px"><div id="{cid}-bar" class="barre-or"></div></div>
  <p class="corps" style="font-size:30px;margin-top:14px;color:rgba(244,241,236,.6)">Analyse en 3D</p>
</div>"""
        j = (e(f"#{cid}-m", de="x: -80, opacity: 0, scale: 1, y: 0") + entree(f"#{cid}-c", 0.2)
             + flotte(f"#{cid}-m", 0.5, D - 0.5, -16)
             + f'        tl.fromTo("#{cid}-bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {max(0.5, d * 0.7):.3f}, ease: "power1.inOut" }}, {t0 + 0.3:.3f});\n')
        return h, j
    if carte == "offre":
        h = carte_offre(cid)
        j = (e(f"#{cid}-offre") + flotte(f"#{cid}-offre", 0.5, D - 0.5, -10)
             + f'        tl.to("#{cid}-off", {{ color: "#B8A07E", duration: 0.12 }}, {t0 + 0.84 * d:.3f});\n'
             + f'        tl.fromTo("#{cid}-off", {{ scale: 1.22 }}, {{ scale: 1, duration: 0.45, ease: "power4.out", transformOrigin: "left center", immediateRender: false }}, {t0 + 0.84 * d:.3f});\n')
        return h, j
    if carte == "bilan":
        h = carte_offre(cid, allume=True) + f"""
<div id="{cid}-b" class="carte or" style="left:250px;top:1090px;width:740px;padding:30px 40px;display:flex;align-items:center;gap:28px">
  <div class="ok"></div><div class="t8" style="font-size:64px">Bilan 3D</div><div class="t9 or" style="font-size:76px">offert.</div>
</div>"""
        j = entree(f"#{cid}-b", 0.35, de="x: 300, opacity: 0, scale: 1, y: 0", ease="power3.out")
        return h, j
    if carte in ("sondage_j", "sondage_p"):
        if carte == "sondage_j":
            options = ["6 h du matin", "22 h"]
            titre, cta, men = "Vous êtes plutôt…", "Séance d’essai offerte, à l’accueil", MENTION_J
            opts = "".join(f'<div id="{cid}-o{k}" style="flex:1;padding:30px 20px;border-radius:30px;border:3px solid rgba(244,241,236,.2);text-align:center">'
                           f'<div class="t9" style="font-size:78px">{o}</div></div>' for k, o in enumerate(options))
            bloc = f'<div style="display:flex;gap:24px;margin-top:26px">{opts}</div>'
        else:
            options = ["Team posing", "Team fontaine", "Team balance"]
            titre, cta, men = "Vous êtes plutôt…", "À activer à l’accueil", MENTION_P
            opts = "".join(f'<div id="{cid}-o{k}" style="display:flex;align-items:center;gap:22px;padding:10px 26px;margin-top:10px;border-radius:24px;border:3px solid rgba(244,241,236,.2)">'
                           f'<div style="width:32px;height:32px;border-radius:50%;border:4px solid rgba(244,241,236,.5)"></div>'
                           f'<div class="t8" style="font-size:48px">{o}</div></div>' for k, o in enumerate(options))
            bloc = f'<div style="margin-top:12px">{opts}</div>'
        h = f"""
<div id="{cid}-s" class="carte" style="left:90px;top:560px;width:900px;padding:36px 44px 40px">
  <div style="display:flex;justify-content:space-between;align-items:center"><span class="etiq">LA SALLE · Urban Valley</span><img src="assets/img/logo-complet.png" alt="LA SALLE" style="width:100px;display:block"></div>
  <div class="t8" style="font-size:58px;margin-top:14px">{titre}</div>
  {bloc}
</div>
<div id="{cid}-cta" class="a" style="left:0;width:1080px;top:{970 if carte == "sondage_j" else 1012}px;display:flex;justify-content:center"><span class="puce or" style="font-size:36px;padding:18px 34px">{cta}</span></div>
{mention(cid, men, 1062 if carte == "sondage_j" else 1094)}"""
        j = e(f"#{cid}-s") + entree(f"#{cid}-cta", 0.6) + f'        tl.from("#{cid}-mention", {{ clipPath: "inset(100% 0% 0% 0%)", duration: 0.5, ease: "power2.out" }}, 0.8);\n'
        k_n = len(options)
        for k in range(k_n):
            t = t0 + 0.2 + k * 0.45
            j += (f'        tl.to("#{cid}-o{k}", {{ borderColor: "#B8A07E", duration: 0.12 }}, {t:.3f});\n'
                  f'        tl.to("#{cid}-o{k}", {{ borderColor: "rgba(244,241,236,0.2)", duration: 0.2 }}, {t + 0.4:.3f});\n')
        return h, j
    if carte == "budget":
        h = f"""
<div id="{cid}-b" class="carte" style="left:110px;top:620px;width:860px;padding:44px 52px">
  <div class="etiq">Votre budget · par semaine</div>
  <div style="display:flex;align-items:center;gap:22px;margin-top:22px">{b.plus(130, f"{cid}-plus")}<span class="t9 or num" style="font-size:230px"><span id="{cid}-n">2,00</span>&nbsp;€</span></div>
  <p class="corps" style="font-size:36px;margin-top:10px">soit 8&nbsp;€ toutes les 4&nbsp;semaines,<br>en plus de votre abonnement.</p>
</div>"""
        j = (flotte(f"#{cid}-b", 0.2, D - 0.2, -12)
             + f'        tl.fromTo("#{cid}-plus", {{ rotation: 0 }}, {{ rotation: 180, duration: 0.6, ease: "back.out(2)", transformOrigin: "50% 50%" }}, {t0 + 0.2:.3f});\n')
        return h, j
    if carte == "duel":
        h = f"""
<div id="{cid}-a" class="carte" style="left:70px;top:640px;width:440px;height:500px;padding:40px 40px">
  <div class="etiq" style="color:rgba(244,241,236,.6)">Option A</div>
  <div class="t8" style="font-size:72px;margin-top:26px;white-space:normal;line-height:.98">Un café<br>à emporter</div>
</div>
<div id="{cid}-b" class="carte or" style="left:540px;top:640px;width:470px;height:500px;padding:40px 40px">
  <div class="etiq">Option B</div>
  <div style="display:flex;align-items:center;gap:14px;margin-top:22px">{b.plus(56)}<span class="t8" style="font-size:66px">Premium</span></div>
  <p class="corps" style="font-size:33px;margin-top:22px;line-height:1.5">Salle de posing<br>Fontaine à boisson<br>sportive<br>Balance 3D</p>
</div>"""
        j = (e(f"#{cid}-a") + entree(f"#{cid}-b", t0 + 0.55 * d, de="x: 200, opacity: 0, scale: 1, y: 0", ease="power3.out")
             + f'        tl.to("#{cid}-a", {{ opacity: 0.35, scale: 0.96, duration: 0.3 }}, {t0 + 0.6 * d:.3f});\n'
             + f'        tl.to("#{cid}-b", {{ scale: 1.04, duration: 0.3, ease: "back.out(2)" }}, {t0 + 0.6 * d + 0.4:.3f});\n')
        return h, j
    if carte == "posing":
        h = f"""
<div id="{cid}-v" class="a photo-r" style="left:70px;top:570px;width:940px;height:590px">
  <video id="{cid}-video" src="assets/video/posing.mp4" muted playsinline data-start="0" data-duration="{D:g}" data-track-index="1" style="display:block;width:940px;height:940px;margin-top:-180px;object-fit:cover"></video>
</div>
<div id="{cid}-c" class="a" style="left:70px;top:1178px;display:flex;gap:16px"><span class="puce or">Salle de posing</span><span class="puce">Photos et vidéos</span></div>"""
        j = (entree(f"#{cid}-v", 0.0) + entree(f"#{cid}-c", 0.35, de="y: 30, opacity: 0, scale: 1"))
        return h, j
    if carte == "fontaine":
        pos = [(80, 620), (720, 600), (40, 820), (820, 800), (40, 1010)]
        puces = "".join(f'<div id="{cid}-s{k}" class="a" style="left:{x}px;top:{y}px"><span class="puce">{s}</span></div>'
                        for k, ((x, y), s) in enumerate(zip(pos, b.SAVEURS)))
        h = f"""
<div id="{cid}-f" class="a" style="left:220px;top:700px;width:640px"><img src="assets/img/fontaine.png" alt="" style="display:block;width:640px"></div>
{puces}
<div id="{cid}-t" class="a" style="left:0;width:1080px;top:1180px;display:flex;justify-content:center"><span class="puce or">1 boisson toutes les 30 min</span></div>"""
        j = e(f"#{cid}-f", de="y: 60, opacity: 0, scale: 0.9") + flotte(f"#{cid}-f", 0.5, D - 0.5, -14)
        for k in range(5):
            j += entree(f"#{cid}-s{k}", 0.6 + 0.3 * k, 0.4, "scale: 0, opacity: 0, y: 0", "back.out(2.4)")
            j += flotte(f"#{cid}-s{k}", 1.0 + 0.3 * k, D - 1.0 - 0.3 * k, -10 if k % 2 else 10)
        j += entree(f"#{cid}-t", t0 + 0.62 * d, 0.4, "y: 30, opacity: 0, scale: 1")
        return h, j
    if carte == "balance":
        h = f"""
<div id="{cid}-m" class="a" style="left:610px;top:570px;width:400px"><img src="assets/img/m60.png" alt="" style="display:block;width:400px"></div>
<div id="{cid}-c" class="carte" style="left:70px;top:720px;width:560px;padding:40px 44px">
  <div class="etiq">Balance 3D</div>
  <div style="display:flex;align-items:center;gap:30px;margin-top:22px">
    <svg width="170" height="170" viewBox="0 0 170 170" style="flex:none"><circle cx="85" cy="85" r="70" fill="none" stroke="rgba(244,241,236,.14)" stroke-width="16"/>
      <circle id="{cid}-r" cx="85" cy="85" r="70" fill="none" stroke="#B8A07E" stroke-width="16" stroke-linecap="round" stroke-dasharray="440" stroke-dashoffset="440" transform="rotate(-90 85 85)"/>
      <text x="85" y="102" text-anchor="middle" fill="#F4F1EC" style="font-family:'Barlow Condensed';font-weight:900;font-size:52px">3D</text></svg>
    <p class="corps" style="font-size:38px">Composition<br>corporelle</p>
  </div>
  <div style="margin-top:26px"><span class="puce">Scan après scan</span></div>
</div>"""
        j = (e(f"#{cid}-m", de="x: 80, opacity: 0, scale: 1, y: 0") + entree(f"#{cid}-c", 0.2)
             + flotte(f"#{cid}-m", 0.5, D - 0.5, -16)
             + f'        tl.to("#{cid}-r", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: {max(0.6, d * 0.7):.3f}, ease: "power1.inOut" }}, {t0 + 0.3:.3f});\n')
        return h, j
    if carte == "engagement":
        h = f"""
<div id="{cid}-c" class="carte" style="left:110px;top:640px;width:860px;padding:44px 52px">
  <div style="display:flex;align-items:center;justify-content:space-between"><span class="etiq">Option Premium</span>
    <div id="{cid}-sw" style="width:150px;height:84px;border-radius:42px;background:rgba(244,241,236,.18);position:relative"><div id="{cid}-k" style="position:absolute;left:8px;top:8px;width:68px;height:68px;border-radius:50%;background:#F4F1EC"></div></div></div>
  <div class="t9" style="font-size:112px;margin-top:26px">Sans engagement</div>
  <div class="t9 or" style="font-size:112px">sur l’option.</div>
  <p class="corps" style="font-size:36px;margin-top:18px;color:rgba(244,241,236,.75)">Résiliable à tout moment.</p>
</div>"""
        j = (e(f"#{cid}-c") + flotte(f"#{cid}-c", 0.5, D - 0.5, -10)
             + f'        tl.to("#{cid}-sw", {{ backgroundColor: "#B8A07E", duration: 0.2 }}, 0.45);\n'
             + f'        tl.to("#{cid}-k", {{ x: 66, backgroundColor: "#0D0D0D", duration: 0.3, ease: "back.out(2)" }}, 0.45);\n')
        return h, j
    raise ValueError(carte)


def scene(cle, k, mt):
    s, r = mt["scenes"][k], mt["repliques"][k]
    spec = SCRIPTS[cle][k]
    cid = spec["id"]
    D = round(s["fin"] - s["debut"], 4)
    t0, d = round(r["debut"] - s["debut"], 3), r["duree"]
    st_html, st_js = sous_titres(cid, spec["st"], spec["or"], t0, d)
    v_html, v_js = visuel(spec["carte"], cid, D, t0, d, k == 0)
    corps = f'<div id="{cid}-c0" class="a" style="inset:0">\n{st_html}\n{v_html}\n</div>'
    return composition(cid, D, corps, st_js + v_js, chrono=spec["carte"] != "posing")


def index(cle, mt):
    hotes = "\n".join(
        f'      <div id="h-{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
        f'data-start="{s["debut"]:.4f}" data-duration="{s["fin"] - s["debut"]:.4f}" data-track-index="{1 + i % 2}" '
        f'data-width="1080" data-height="1920" style="z-index:{i + 2}"></div>'
        for i, s in enumerate(mt["scenes"]))
    D = mt["duree"]
    return f"""<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0D0D0D; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #0D0D0D; }}
      [data-composition-id="main"] > div[data-composition-src] {{ position: absolute; inset: 0; }}
{FOND_INDEX}
    </style>
  </head>
  <body>
    <!-- LA SALLE, janvier 2027, version voix off ({mt.get("voix", "")}) : {len(mt["scenes"])} répliques, {D:g} s, {FPS} i/s -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D:g}" data-width="1080" data-height="1920" data-fps="{FPS}">
      <div id="bg" style="z-index:1">
        <div id="halo-a" class="halo" style="left:-420px;top:380px;width:1400px;height:1400px;background:radial-gradient(circle, rgba(184,160,126,0.26) 0%, rgba(184,160,126,0) 62%)"></div>
        <div id="halo-b" class="halo" style="left:300px;top:900px;width:1300px;height:1300px;background:radial-gradient(circle, rgba(150,156,168,0.16) 0%, rgba(150,156,168,0) 62%)"></div>
      </div>
{hotes}
      <audio id="son" src="assets/audio/mix.wav" data-start="0" data-duration="{D:g}" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.to("#halo-a", {{ x: 360, y: -260, duration: {D / 2:.3f}, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0);
      tl.to("#halo-b", {{ x: -380, y: -420, duration: {D / 2:.3f}, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""


def projet(cle):
    nom = PROJETS[cle]
    p = os.path.join(RACINE, nom)
    for d in ("assets/fonts", "assets/vendor", "assets/img", "assets/video", "assets/audio", "compositions"):
        os.makedirs(os.path.join(p, d), exist_ok=True)
    for f in os.listdir(os.path.join(MD, "_sources-premium", "fonts")):
        shutil.copy2(os.path.join(MD, "_sources-premium", "fonts", f), os.path.join(p, "assets", "fonts", f))
    shutil.copy2(os.path.join(MD, "_sources-premium", "js", "gsap.min.js"), os.path.join(p, "assets", "vendor", "gsap.min.js"))
    for sous in ("img", "video"):
        dossier = os.path.join(RACINE, "_communs", sous)
        for f in os.listdir(dossier):
            shutil.copy2(os.path.join(dossier, f), os.path.join(p, "assets", sous, f))
    shutil.copy2(os.path.join(RACINE, "_communs", f"mix_{cle}.wav"), os.path.join(p, "assets", "audio", "mix.wav"))
    b.ecrire(os.path.join(p, "hyperframes.json"), open(os.path.join(RACINE, "story-916-janvier", "hyperframes.json"), encoding="utf-8").read())
    b.ecrire(os.path.join(p, "package.json"), f"""{{
  "name": "lasalle-janvier-premium-{nom}",
  "private": true,
  "type": "module",
  "scripts": {{
    "dev": "npx --yes hyperframes@0.8.181 preview",
    "check": "npx --yes hyperframes@0.8.181 check",
    "render": "npx --yes hyperframes@0.8.181 render"
  }}
}}
""")
    b.ecrire(os.path.join(p, "meta.json"), f'{{\n  "id": "lasalle-janvier-premium-{nom}",\n  "name": "lasalle-janvier-premium-{nom}",\n  "createdAt": "2026-12-16T21:30:00.000Z"\n}}\n')
    return p


def main():
    for cle in SCRIPTS:
        mt = json.load(open(os.path.join(RACINE, "_communs", f"minutage_{cle}.json"), encoding="utf-8"))
        for s in mt["scenes"]:       # bornes calées sur les images, au dix-millième près, sans chevauchement
            s["debut"], s["fin"] = round(round(s["debut"] * FPS) / FPS, 4), round(round(s["fin"] * FPS) / FPS, 4)
        p = projet(cle)
        for f in os.listdir(os.path.join(p, "compositions")):
            os.remove(os.path.join(p, "compositions", f))
        b.ecrire(os.path.join(p, "index.html"), index(cle, mt))
        for k, s in enumerate(mt["scenes"]):
            b.ecrire(os.path.join(p, "compositions", f"{s['id']}.html"), scene(cle, k, mt))
        print("Écrit :", p, f"({mt['duree']:g} s)")


if __name__ == "__main__":
    main()
