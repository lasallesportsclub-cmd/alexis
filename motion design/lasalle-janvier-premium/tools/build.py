"""Janvier à LA SALLE : deux stories 9:16 de 15 s, 30 i/s, 120 BPM (demande du 16/12/2026).

1. « Plus d'excuses » (story-916-janvier) : la salle en vraies photos, les excuses balayées une à une, puis l'offre de
   janvier : option Premium, 4 premières semaines offertes et bilan 3D offert.
     0–2,5 s     accroche « VOUS N'AVEZ PLUS D'EXCUSES. » sur les photos de la salle (une coupe par seconde)
     2,5–9,5 s   quatre excuses numérotées (1,75 s chacune) : la question barrée par le trait or, la réponse dans un cartouche
     9,5–10 s    cassure (musique coupée) : « ET EN JANVIER, »
     10–12,5 s   « OPTION PREMIUM · 4 PREMIÈRES SEMAINES OFFERTES. + VOTRE BILAN 3D OFFERT. »
     12,5–15 s   carte finale : « ON VOUS ATTEND. », séance d'essai offerte, mention
2. « Option Premium » (story-916-premium) : ce que contient l'option.
     0–3 s       accroche « 3 SERVICES EN PLUS. +2 € TTC/SEM. » et les trois vignettes
     3–9 s       01 la salle de posing, 02 la fontaine à boisson sportive, 03 la balance 3D (2 s chacune)
     9–9,5 s     cassure : « ET LE TOUT, »
     9,5–12 s    « +2 € TTC/SEM. », son qualificatif, « SANS ENGAGEMENT SUR L'OPTION. »
     12–15 s     carte finale : « À ACTIVER À L'ACCUEIL. », offre de janvier, mention

Coupes franches ; le premier élément de chaque scène est là dès la coupe. Charte « Le Trait Oblique »
(_sources-premium/shared/frame.md) : noir, blanc cassé, or ; Barlow Condensed et DM Sans ; pente 0,42 ; « + » or de
l'option ; chaque prix porte son qualificatif (règles du BRIEF Premium). Vouvoiement. Repères : VIDEOS (scènes) et
T (instants absolus), lus aussi par tools/musique.py et tools/livrer.py.

Usage : python3 tools/photos.py ; python3 tools/build.py   (puis tools/musique.py, rendu, tools/livrer.py)
Recopie dans <projet>/assets/ (ignorés par git) : polices et GSAP (_sources-premium/), images et vidéo (_communs/),
musique (_communs/).
"""
import os
import shutil

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
MD = os.path.normpath(os.path.join(RACINE, ".."))

FPS = 30
VIDEOS = {
    "janvier": {"projet": "story-916-janvier", "nom": "Plus_d_excuses", "duree": 15.0, "cassure": (9.5, 10.0),
                "scenes": [("s1", 0.0, 2.5), ("s2", 2.5, 4.25), ("s3", 4.25, 6.0), ("s4", 6.0, 7.75),
                           ("s5", 7.75, 9.5), ("s6", 9.5, 10.0), ("s7", 10.0, 12.5), ("s8", 12.5, 15.0)]},
    "premium": {"projet": "story-916-premium", "nom": "Option_Premium", "duree": 15.0, "cassure": (9.0, 9.5),
                "scenes": [("s1", 0.0, 3.0), ("s2", 3.0, 5.0), ("s3", 5.0, 7.0), ("s4", 7.0, 9.0),
                           ("s5", 9.0, 9.5), ("s6", 9.5, 12.0), ("s7", 12.0, 15.0)]},
}
BARRE, REPONSE = 0.45, 0.6            # dans chaque excuse : le trait barre la question, puis la réponse arrive
T = {
    "janvier": {"photos": [1.0, 2.0], "excuses": [2.5, 4.25, 6.0, 7.75], "offertes": 10.3, "qualif": 10.6,
                "bilan": 11.25, "offert": 11.45, "fin": 12.5, "attend": 12.9, "essai": 13.2},
    "premium": {"vignettes": [0.5, 1.0, 1.5], "services": [3.0, 5.0, 7.0], "saveurs": [5.6, 5.85, 6.1, 6.35],
                "prix": 9.5, "engagement": 10.6, "fin": 12.0, "accueil": 12.4, "offre": 12.85},
}

# ---------------------------------------------------------------- textes (vouvoiement, LA SALLE)
INFOS = "Urban Valley · 7j/7 · 6h–23h"
EXCUSES = [  # (question, réponse, photo ou produit, compteur)  ⚠ 200 places et 1 200 m² : A_valider.md
    (("Pas le", "temps ?"), ("7j/7,", "de 6h à 23h."), "smith", None),
    (("Pas de", "parking ?"), ("<span id=\"{cid}-n\" class=\"num\">200</span> places", "de parking."), "vestiaires", 200),
    (("Pas assez de", "machines ?"), ("<span id=\"{cid}-n\" class=\"num\">1&#8239;200</span> m²", "équipés."), "halteres", 1200),
    (("Pas de", "suivi ?"), ("Votre corps", "analysé en 3D."), "m60", None),
]
QUALIF_OFFRE = "puis 2&nbsp;€ TTC/sem. (8&nbsp;€ toutes les 4&nbsp;sem.)"
QUALIF_PRIX = ("soit 8&nbsp;€ toutes les 4&nbsp;semaines,", "en plus de votre abonnement.")
MENTION_J = ("Option Premium en plus de l’abonnement LA&nbsp;SALLE, sans engagement sur l’option. "
             "Offre de janvier, conditions à l’accueil.")
MENTION_P = ("Option en plus de l’abonnement LA&nbsp;SALLE. Une boisson toutes les 30&nbsp;minutes. "
             "Sans engagement sur l’option.")
SAVEURS = ["Passion", "Pastèque", "Ice tea", "Ananas", "Multifruit"]

POLICES = "".join(
    f'@font-face {{ font-family: "{f}"; font-weight: {w}; font-style: {s}; font-display: block; '
    f'src: url("assets/fonts/{fic}") format("woff2"); }}\n'
    for f, w, s, fic in [
        ("Barlow Condensed", 800, "normal", "barlow-condensed-latin-800-normal.woff2"),
        ("Barlow Condensed", 800, "italic", "barlow-condensed-latin-800-italic.woff2"),
        ("Barlow Condensed", 900, "normal", "barlow-condensed-latin-900-normal.woff2"),
        ("Barlow Condensed", 900, "italic", "barlow-condensed-latin-900-italic.woff2"),
        ("DM Sans", 500, "normal", "dm-sans-latin-500-normal.woff2"),
        ("DM Sans", 700, "normal", "dm-sans-latin-700-normal.woff2"),
    ])

CSS = POLICES + """
.fr { position: absolute; inset: 0; overflow: hidden; color: #F4F1EC; font-family: "Barlow Condensed", sans-serif; font-kerning: normal; }
.fr * { margin: 0; padding: 0; box-sizing: border-box; }
.fr .a { position: absolute; }
.fr .m { position: absolute; overflow: hidden; }
.fr .kick { font-family: "DM Sans", sans-serif; font-weight: 500; font-size: 34px; letter-spacing: .16em; text-transform: uppercase; color: #B8A07E; white-space: nowrap; line-height: 1; }
.fr .t9 { font-weight: 900; text-transform: uppercase; line-height: .88; letter-spacing: -.005em; white-space: nowrap; }
.fr .t8 { font-weight: 800; text-transform: uppercase; line-height: 1; white-space: nowrap; }
.fr .it { font-style: italic; }
.fr .or { color: #B8A07E; }
.fr .corps { font-family: "DM Sans", sans-serif; font-weight: 500; line-height: 1.3; color: #F4F1EC; letter-spacing: -.01em; }
.fr .num { font-variant-numeric: tabular-nums; }
.fr .mention { background: #222222; color: #F4F1EC; font-family: "DM Sans", sans-serif; font-weight: 500; letter-spacing: -.01em; line-height: 1.18; }
.fr .filet { background: #B8A07E; }
.fr .ql { display: inline-block; position: relative; }
.fr .ql .barre { position: absolute; left: -12px; right: -12px; top: 40%; height: 16px; background: #B8A07E; transform-origin: left center; }
.fr .rep { background: #0D0D0D; }
.fr .photo { overflow: hidden; background: #222222; }
.fr .photo img { display: block; width: 100%; height: 100%; object-fit: cover; }
.fr .vign { background: #222222; overflow: hidden; border: 3px solid rgba(244,241,236,.18); }
.fr .vign .lib { position: absolute; left: 0; right: 0; bottom: 0; height: 52px; background: #0D0D0D; font-weight: 800; font-size: 32px; text-transform: uppercase; letter-spacing: .03em; line-height: 52px; text-align: center; white-space: nowrap; }
.fr .plus { position: relative; flex: none; }
.fr .plus i { position: absolute; background: #B8A07E; }
"""

FOND_CSS = """
.fond { position: absolute; inset: 0; background: #0D0D0D; overflow: hidden; }
.fond .b { position: absolute; top: 0; height: 100%; background: rgba(244,241,236,.022); }
.fond::after { content: ""; position: absolute; inset: 0; opacity: .7; mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n' color-interpolation-filters='sRGB'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
"""
PAD = 30


def fond(h, cid=""):
    """Canvas, deux bandes obliques à peine plus claires (pente 0,42), grain fin (frame.md)."""
    d = round(0.42 * h)
    return (f'<div class="fond">'
            f'<div id="{cid}b1" class="b" style="left:-{d}px;width:{d + 380}px;clip-path:polygon({d}px 0,100% 0,calc(100% - {d}px) 100%,0 100%)"></div>'
            f'<div id="{cid}b2" class="b" style="left:{1080 - 260}px;width:{d + 420}px;clip-path:polygon({d}px 0,100% 0,calc(100% - {d}px) 100%,0 100%)"></div>'
            f'</div>')


def composition(cid, duree, corps, script, chrono=True):
    """chrono=False : la scène contient une vidéo, qui porte elle-même son data-start (pas de parent minuté)."""
    scene_attrs = (f'class="fr clip" data-start="0" data-duration="{duree:g}" data-track-index="0"' if chrono
                   else 'class="fr"')
    return f"""<!doctype html>
<html lang="fr">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template id="{cid}-template">
      <style>
{CSS}
{FOND_CSS}
        #{cid}-root {{ position: absolute; inset: 0; }}
      </style>
      <div id="{cid}-root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{duree:g}">
        <div id="{cid}-scene" {scene_attrs} style="width:1080px;height:1920px">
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


def scene(cid, debut, fin, contenu, js, chrono=True):
    corps = f'{fond(1920, cid + "-")}\n<div id="{cid}-c" class="a" style="inset:0">\n{contenu}\n</div>'
    return composition(cid, round(fin - debut, 3), corps, js, chrono)


def cache(left, top, w, inner, mid, pad=PAD, attrs=""):
    """Glissement masqué : top est le haut du texte ; le cache déborde de pad au-dessus et au-dessous."""
    return (f'<div class="m" style="left:{left}px;top:{top - pad}px;width:{w}px;padding:{pad}px 0" '
            f'data-layout-allow-overflow{attrs}><div id="{mid}">{inner}</div></div>')


def monte(mid, t, d=0.45, pad=PAD, ease="power3.out"):
    return (f'        tl.fromTo("#{mid}", {{ yPercent: 100, y: {2 * pad} }}, '
            f'{{ yPercent: 0, y: 0, duration: {d}, ease: "{ease}" }}, {t:.3f});\n')


def frappe(sel, t, origine="left center", echelle=1.35):
    """Le mot frappe : il entre trop grand et se pose en 0,45 s, dévoilé de gauche à droite."""
    return (f'        tl.fromTo("{sel}", {{ scale: {echelle}, clipPath: "inset(0% 100% 0% 0%)" }}, {{ scale: 1, clipPath: "inset(0% 0% 0% 0%)", '
            f'duration: 0.45, ease: "power4.out", transformOrigin: "{origine}" }}, {t:.3f});\n')


def poussee(sel, duree, de=1.0, a=1.06, origine="50% 30%"):
    """Poussée lente sur une photo (le cadre ne bouge pas, l'image grandit)."""
    return (f'        tl.fromTo("{sel}", {{ scale: {de} }}, {{ scale: {a}, duration: {duree:g}, ease: "none", '
            f'transformOrigin: "{origine}" }}, 0);\n')


def plus(s, ident=""):
    """« + » or de l'option : barre horizontale à plat, barre verticale penchée de 0,42 ; épaisseur 22 % (frame.md)."""
    e = round(0.22 * s)
    c = s / 2
    hb = f'<i style="left:0;top:{round(c - e / 2)}px;width:{s}px;height:{e}px"></i>'
    x_bas, x_haut = c - e / 2 - 0.21 * s, c - e / 2 + 0.21 * s
    vb = (f'<i style="left:0;top:0;width:{s}px;height:{s}px;clip-path:polygon({x_haut:.1f}px 0,{x_haut + e:.1f}px 0,'
          f'{x_bas + e:.1f}px {s}px,{x_bas:.1f}px {s}px)"></i>')
    return f'<div{f" id={chr(34)}{ident}{chr(34)}" if ident else ""} class="plus" style="width:{s}px;height:{s}px">{hb}{vb}</div>'


def photo(cid, nom, top, h=1280, pos="50% 0%"):
    return (f'<div id="{cid}-ph" class="a photo" data-layout-allow-overflow style="left:0;top:{top}px;width:1080px;height:{h}px">'
            f'<img id="{cid}-phi" src="assets/img/photo-{nom}.jpg" alt="" style="object-position:{pos}"></div>\n'
            f'<div id="{cid}-fil" class="a filet" style="left:0;top:{top - 6}px;width:1080px;height:6px;transform-origin:left center"></div>')


def logo(cid, top, w=300):
    return (f'<div id="{cid}-logo" class="a" style="left:{(1080 - w) // 2}px;top:{top}px;width:{w}px">'
            f'<img src="assets/img/logo-complet.png" alt="LA SALLE" style="display:block;width:{w}px"></div>')


# ================================================================ 1. « Plus d'excuses » (janvier)
def j_accroche():
    debut, fin = 0.0, 2.5
    imgs = ""
    for i, nom in enumerate(["cardio", "rack", "halteres"]):
        vis = "" if i == 0 else "opacity:0;"
        imgs += (f'<img id="s1-p{i}" src="assets/img/photo-{nom}.jpg" alt="" class="a" '
                 f'style="{vis}left:0;top:0;width:1080px;height:1100px;object-fit:cover;object-position:50% 0%">')
    contenu = f"""
<div class="a kick" style="left:96px;top:300px">LA SALLE · Conflans</div>
<div id="s1-titre" class="a" style="left:92px;top:356px">
  <div class="t9" style="font-size:150px">Vous n’avez</div>
  <div class="t9 or" style="font-size:150px">plus</div>
  <div class="t9" style="font-size:150px">d’excuses.</div>
</div>
<div id="s1-ph" class="a photo" data-layout-allow-overflow style="left:0;top:820px;width:1080px;height:1100px">{imgs}</div>
<div id="s1-fil" class="a filet" style="left:0;top:814px;width:1080px;height:6px;transform-origin:left center"></div>
"""
    js = (f'        tl.fromTo("#s1-titre", {{ scale: 1 }}, {{ scale: 1.04, duration: {fin - debut:g}, ease: "none", transformOrigin: "left center" }}, 0);\n'
          + poussee("#s1-ph", fin - debut, 1.0, 1.05)
          + f'        tl.fromTo("#s1-fil", {{ scaleX: 0.3 }}, {{ scaleX: 1, duration: 0.9, ease: "power2.out" }}, 0);\n')
    for i, t in enumerate(T["janvier"]["photos"]):          # coupes franches entre photos, sur le temps
        js += f'        tl.set("#s1-p{i + 1}", {{ opacity: 1 }}, {t - debut:.3f});\n'
    return scene("s1", debut, fin, contenu, js)


def j_excuse(i):
    cid, debut, fin = VIDEOS["janvier"]["scenes"][1 + i]
    (q1, q2), (r1, r2), visuel, compteur = EXCUSES[i]
    r1, r2 = r1.format(cid=cid), r2.format(cid=cid)
    hr = 2 * round(0.88 * 112) + 40                          # hauteur du cartouche : deux lignes de 112 px + marges
    d = round(0.42 * hr)
    if visuel == "m60":
        decor = (f'<div id="{cid}-prod" class="a" style="left:580px;top:668px;width:460px">'
                 f'<img src="assets/img/m60.png" alt="" style="display:block;width:460px"></div>\n'
                 f'<div id="{cid}-fil" class="a filet" style="left:0;top:634px;width:1080px;height:6px;transform-origin:left center"></div>')
        anim = (f'        tl.fromTo("#{cid}-prod", {{ y: 30, scale: 0.96 }}, {{ y: -10, scale: 1, duration: {fin - debut:g}, ease: "power2.out", transformOrigin: "50% 100%" }}, 0);\n')
    else:
        decor = photo(cid, visuel, 640)
        anim = poussee(f"#{cid}-phi", fin - debut)
    contenu = f"""
<div class="a kick" style="left:96px;top:300px">Excuse n° {i + 1:02d}</div>
<div id="{cid}-q" class="a" data-layout-allow-occlusion style="left:92px;top:356px">
  <div class="t9" style="font-size:128px"><span class="ql">{q1}<div id="{cid}-b1" class="barre"></div></span></div>
  <div class="t9" style="font-size:128px"><span class="ql">{q2}<div id="{cid}-b2" class="barre"></div></span></div>
</div>
{decor}
<div id="{cid}-rep" class="a rep" style="left:56px;top:{1236 - hr}px;height:{hr}px;padding:22px 40px 0 {d + 16}px;clip-path:polygon({d}px 0,100% 0,100% 100%,0 100%)">
  <div id="{cid}-rt" class="t9 or" style="font-size:112px">{r1}<br>{r2}</div>
</div>
"""
    js = (anim
          + f'        tl.fromTo("#{cid}-fil", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, 0);\n'
          + f'        tl.fromTo("#{cid}-b1", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.2, ease: "power3.out" }}, {BARRE:.3f});\n'
          + f'        tl.fromTo("#{cid}-b2", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.2, ease: "power3.out" }}, {BARRE + 0.08:.3f});\n'
          + f'        tl.to("#{cid}-q .t9", {{ opacity: 0.4, duration: 0.25, ease: "power1.out" }}, {BARRE + 0.1:.3f});\n'
          + f'        tl.fromTo("#{cid}-rep", {{ clipPath: "polygon({d}px 0,{d}px 0,0px 100%,0px 100%)" }}, '
            f'{{ clipPath: "polygon({d}px 0,100% 0,100% 100%,0 100%)", duration: 0.3, ease: "power3.out" }}, {REPONSE:.3f});\n'
          + f'        tl.fromTo("#{cid}-rt", {{ x: -60 }}, {{ x: 0, duration: 0.45, ease: "power4.out" }}, {REPONSE:.3f});\n')
    if compteur:
        js += (f'        const c{cid} = {{ v: 0 }};\n'
               f'        const e{cid} = document.querySelector("#{cid}-n");\n'
               f'        tl.fromTo(c{cid}, {{ v: 0 }}, {{ v: {compteur}, duration: 0.55, ease: "power2.out", '
               f'onUpdate: () => {{ e{cid}.textContent = Math.round(c{cid}.v).toLocaleString("fr-FR"); }} }}, {REPONSE:.3f});\n')
    return scene(cid, debut, fin, contenu, js)


def j_cassure():
    cid, debut, fin = VIDEOS["janvier"]["scenes"][5]
    contenu = """
<div id="s6-l" class="a" style="left:92px;top:640px">
  <div class="t9" style="font-size:230px">Et en</div>
  <div class="t9 or" style="font-size:230px">janvier,</div>
</div>
"""
    js = '        tl.fromTo("#s6-l", { scale: 1 }, { scale: 1.06, duration: 0.5, ease: "none", transformOrigin: "left center" }, 0);\n'
    return scene(cid, debut, fin, contenu, js)


def j_offre():
    cid, debut, fin = VIDEOS["janvier"]["scenes"][6]
    t = T["janvier"]
    contenu = f"""
<div class="a" style="left:96px;top:290px;display:flex;align-items:center;gap:18px">{plus(44)}<div class="kick" style="font-size:38px">Option Premium</div></div>
<div class="a" style="left:92px;top:366px">
  <div class="t9" style="font-size:126px">4 premières</div>
  <div class="t9" style="font-size:126px">semaines</div>
</div>
<div id="s7-off" class="a t9 or" style="left:92px;top:592px;font-size:196px">Offertes.</div>
{cache(96, 784, 888, f'<p class="corps" style="font-size:36px;white-space:nowrap">{QUALIF_OFFRE}</p>', "s7-q", 20)}
<div id="s7-fq" class="a filet" style="left:96px;top:872px;width:888px;height:4px;transform-origin:left center"></div>
<div class="a" style="left:96px;top:922px">{plus(84, "s7-plus")}</div>
{cache(206, 914, 800, '<div class="t9" style="font-size:112px">Votre bilan 3D</div>', "s7-b1", 24)}
<div id="s7-b2" class="a t9 or" style="left:202px;top:1024px;font-size:150px">offert.</div>
{photo("s7", "hacksquat", 1206, 714, "50% 12%")}
"""
    js = (frappe("#s7-off", t["offertes"] - debut)
          + monte("s7-q", t["qualif"] - debut, 0.4, 20)
          + f'        tl.fromTo("#s7-fq", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, {t["qualif"] - debut:.3f});\n'
          + poussee("#s7-phi", fin - debut)
          + f'        tl.fromTo("#s7-fil", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.6, ease: "power3.out" }}, 0);\n'
          + f'        tl.fromTo("#s7-plus", {{ scale: 0, rotation: -90 }}, {{ scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)", transformOrigin: "50% 50%" }}, {t["bilan"] - debut - 0.05:.3f});\n'
          + monte("s7-b1", t["bilan"] - debut, 0.4, 24)
          + frappe("#s7-b2", t["offert"] - debut))
    return scene(cid, debut, fin, contenu, js)


def j_fin():
    cid, debut, fin = VIDEOS["janvier"]["scenes"][7]
    t = T["janvier"]
    contenu = f"""
{logo("s8", 290)}
{cache(40, 500, 1000, '<div class="t9" style="font-size:176px;text-align:center">On vous</div>', "s8-l1")}
{cache(40, 655, 1000, '<div class="t9 or" style="font-size:176px;text-align:center">attend.</div>', "s8-l2")}
{cache(40, 840, 1000, '<p class="corps" style="font-size:40px;text-align:center">Votre séance d’essai est offerte, à l’accueil.</p>', "s8-l3", 20)}
{cache(40, 918, 1000, f'<div class="kick" style="text-align:center">{INFOS}</div>', "s8-l4", 20, " data-layout-allow-occlusion")}
<p id="s8-mention" class="a mention" style="left:108px;top:1010px;width:864px;padding:20px 30px;font-size:40px;text-align:center">{MENTION_J}</p>
"""
    js = (f'        tl.from("#s8-logo", {{ clipPath: "inset(0% 0% 100% 0%)", y: -30, duration: 0.45, ease: "power3.out" }}, 0.0);\n'
          + monte("s8-l1", 0.15, 0.45) + monte("s8-l2", t["attend"] - debut, 0.45)
          + monte("s8-l3", t["essai"] - debut, 0.45, 20) + monte("s8-l4", t["essai"] - debut + 0.15, 0.45, 20)
          + f'        tl.from("#s8-mention", {{ clipPath: "inset(100% 0% 0% 0%)", duration: 0.5, ease: "power2.out" }}, 0.55);\n')
    return scene(cid, debut, fin, contenu, js)


# ================================================================ 2. « Option Premium »
def vignette(cid, k, x, y, w, h, img, lib, contain=False):
    style = ("object-fit:contain;padding:14px 10px 0" if contain else "object-fit:cover")
    return (f'<div id="{cid}-v{k}" class="a vign" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="assets/img/{img}" alt="" style="display:block;width:100%;height:{h - 52}px;{style}">'
            f'<div class="lib">{lib}</div></div>')


def p_accroche():
    debut, fin = 0.0, 3.0
    w, g = 280, 24
    vign = "".join(vignette("s1", k, 100 + k * (w + g), 994, w, 250, img, lib, k > 0)
                   for k, (img, lib) in enumerate([("posing.jpg", "Posing"), ("fontaine.png", "Fontaine"), ("m60.png", "Balance 3D")]))
    contenu = f"""
<div class="a kick" style="left:96px;top:300px">LA SALLE · Option Premium</div>
<div id="s1-titre" class="a" style="left:92px;top:356px">
  <div class="t9" style="font-size:150px">3 services</div>
  <div class="t9 or" style="font-size:150px">en plus.</div>
</div>
<div id="s1-prix" class="a" style="left:96px;top:640px;display:flex;align-items:center;gap:20px">
  {plus(120)}
  <div class="t9 or num" style="font-size:200px">2&nbsp;€</div>
  <div class="t8" style="font-size:62px;line-height:1.02">TTC<br>/ sem.</div>
</div>
<div class="a corps" style="left:100px;top:850px;font-size:36px;white-space:nowrap">{QUALIF_PRIX[0]}<br>{QUALIF_PRIX[1]}</div>
{vign}
"""
    js = (f'        tl.fromTo("#s1-titre", {{ scale: 1 }}, {{ scale: 1.04, duration: {fin - debut:g}, ease: "none", transformOrigin: "left center" }}, 0);\n'
          + f'        tl.fromTo("#s1-prix", {{ scale: 1 }}, {{ scale: 1.05, duration: {fin - debut:g}, ease: "none", transformOrigin: "left center" }}, 0);\n')
    for k, t in enumerate(T["premium"]["vignettes"]):     # chaque service s'allume sur le temps : le filet devient or
        js += (f'        tl.to("#s1-v{k}", {{ borderColor: "#B8A07E", duration: 0.12, ease: "power1.out" }}, {t:.3f});\n'
               f'        tl.fromTo("#s1-v{k}", {{ y: 0 }}, {{ y: -14, duration: 0.25, ease: "power3.out", yoyo: true, repeat: 1 }}, {t:.3f});\n')
    return scene("s1", debut, fin, contenu, js)


def entete(cid, n, lignes, taille, interligne=0.88):
    titre = "".join(f'<div class="t9{" or" if i == len(lignes) - 1 else ""}" style="font-size:{taille}px;line-height:{interligne}">{l}</div>'
                    for i, l in enumerate(lignes))
    return (f'<div class="a" style="left:96px;top:290px;display:flex;align-items:center;gap:16px">{plus(40)}'
            f'<div class="kick">Inclus · {n:02d} / 03</div></div>\n'
            f'<div id="{cid}-titre" class="a" style="left:92px;top:356px">{titre}</div>')


def p_posing():
    cid, debut, fin = VIDEOS["premium"]["scenes"][1]
    contenu = f"""
{entete(cid, 1, ["La salle", "de posing."], 140)}
{cache(96, 620, 888, '<p class="corps" style="font-size:40px">Pour vos photos et vos vidéos.</p>', f"{cid}-d", 20)}
<div id="{cid}-cadre" class="a photo" style="left:0;top:720px;width:1080px;height:1080px">
  <video id="{cid}-video" src="assets/video/posing.mp4" muted playsinline data-start="0" data-duration="{fin - debut:g}" data-track-index="1" style="display:block;width:1080px;height:1080px;object-fit:cover"></video>
</div>
<div id="{cid}-fil" class="a filet" style="left:0;top:714px;width:1080px;height:6px;transform-origin:left center"></div>
"""
    js = (monte(f"{cid}-d", 0.2, 0.4, 20)
          + f'        tl.fromTo("#{cid}-fil", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, 0);\n'
          + f'        tl.fromTo("#{cid}-cadre", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {fin - debut:g}, ease: "none", transformOrigin: "50% 40%" }}, 0);\n')
    return scene(cid, debut, fin, contenu, js, chrono=False)


def p_fontaine():
    cid, debut, fin = VIDEOS["premium"]["scenes"][2]
    t = T["premium"]
    pile = "".join(cache(356, 780, 620, f'<div class="t9 or" data-layout-allow-occlusion style="font-size:96px">{s}</div>', f"{cid}-s{k}", 18,
                         " data-layout-allow-overlap data-layout-allow-occlusion")
                   for k, s in enumerate(SAVEURS))
    contenu = f"""
{entete(cid, 2, ["La fontaine", "à boisson", "sportive."], 112, 0.98)}
<div class="a kick" style="left:96px;top:812px">5 saveurs&nbsp;:</div>
{pile}
<div id="{cid}-prod" class="a" style="left:150px;top:930px;width:780px">
  <img src="assets/img/fontaine.png" alt="" style="display:block;width:780px">
</div>
{cache(96, 1520, 888, '<p class="corps" style="font-size:36px">Une boisson toutes les 30&nbsp;minutes.</p>', f"{cid}-d", 20)}
"""
    js = (f'        tl.fromTo("#{cid}-prod", {{ y: 40, scale: 0.94 }}, {{ y: 0, scale: 1, duration: 0.6, ease: "power3.out", transformOrigin: "50% 100%" }}, 0);\n'
          + f'        tl.to("#{cid}-prod", {{ y: -14, duration: {fin - debut - 0.6:g}, ease: "sine.inOut" }}, 0.6);\n'
          + monte(f"{cid}-d", 0.3, 0.4, 20))
    # « Passion » est là dès la coupe ; puis les saveurs défilent en rouleau, même durée et même courbe (jamais superposées)
    for k, ts in enumerate(t["saveurs"]):
        js += (f'        tl.to("#{cid}-s{k}", {{ yPercent: -100, y: -36, duration: 0.2, ease: "power3.inOut" }}, {ts - debut:.3f});\n'
               + monte(f"{cid}-s{k + 1}", ts - debut, 0.2, 18, "power3.inOut"))
    return scene(cid, debut, fin, contenu, js)


def p_balance():
    cid, debut, fin = VIDEOS["premium"]["scenes"][3]
    contenu = f"""
{entete(cid, 3, ["La balance", "3D."], 140)}
<div id="{cid}-prod" class="a" style="left:610px;top:560px;width:400px">
  <img src="assets/img/m60.png" alt="" style="display:block;width:400px">
</div>
{cache(96, 690, 520, '<p class="corps" style="font-size:42px">Votre composition<br>corporelle,<br>analysée en 3D.</p>', f"{cid}-d", 20)}
<div id="{cid}-fil" class="a filet" style="left:96px;top:900px;width:420px;height:4px;transform-origin:left center"></div>
{cache(96, 940, 500, '<p class="corps" style="font-size:36px;color:rgba(244,241,236,.72)">Suivez vos progrès,<br>scan après scan.</p>', f"{cid}-e", 20)}
"""
    js = (f'        tl.fromTo("#{cid}-prod", {{ x: 60, rotationY: -18 }}, {{ x: 0, rotationY: 0, duration: 0.7, ease: "power3.out", transformPerspective: 1400 }}, 0);\n'
          + f'        tl.to("#{cid}-prod", {{ y: -16, duration: {fin - debut - 0.7:g}, ease: "sine.inOut" }}, 0.7);\n'
          + monte(f"{cid}-d", 0.2, 0.45, 20)
          + f'        tl.fromTo("#{cid}-fil", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.4, ease: "power3.out" }}, 0.55);\n'
          + monte(f"{cid}-e", 0.7, 0.45, 20))
    return scene(cid, debut, fin, contenu, js)


def p_cassure():
    cid, debut, fin = VIDEOS["premium"]["scenes"][4]
    contenu = """
<div id="s5-l" class="a" style="left:92px;top:640px">
  <div class="t9" style="font-size:230px">Et le</div>
  <div class="t9 or" style="font-size:230px">tout,</div>
</div>
"""
    js = '        tl.fromTo("#s5-l", { scale: 1 }, { scale: 1.06, duration: 0.5, ease: "none", transformOrigin: "left center" }, 0);\n'
    return scene(cid, debut, fin, contenu, js)


def p_prix():
    cid, debut, fin = VIDEOS["premium"]["scenes"][5]
    t = T["premium"]
    contenu = f"""
<div class="a kick" style="left:96px;top:300px">Option Premium</div>
<div id="s6-prix" class="a" style="left:80px;top:350px;display:flex;align-items:center;gap:26px">
  {plus(190, "s6-plus")}
  <div id="s6-p" class="t9 or num" style="font-size:340px">2&nbsp;€</div>
</div>
<div class="a t8" style="left:96px;top:676px;font-size:72px">TTC par semaine</div>
<div class="a corps" style="left:96px;top:772px;font-size:38px;white-space:nowrap">{QUALIF_PRIX[0]}<br>{QUALIF_PRIX[1]}</div>
<div id="s6-fil" class="a filet" style="left:96px;top:900px;width:888px;height:4px;transform-origin:left center"></div>
{cache(96, 950, 888, '<div class="t9" style="font-size:120px">Sans engagement</div>', "s6-e1")}
{cache(96, 1062, 888, '<div class="t9 or" style="font-size:120px">sur l’option.</div>', "s6-e2")}
"""
    js = (frappe("#s6-p", 0.0, "left center", 1.25)
          + f'        tl.fromTo("#s6-plus", {{ rotation: -90, scale: 0.6 }}, {{ rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2)", transformOrigin: "50% 50%" }}, 0);\n'
          + f'        tl.fromTo("#s6-fil", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, 0.5);\n'
          + monte("s6-e1", t["engagement"] - debut, 0.45) + monte("s6-e2", t["engagement"] - debut + 0.2, 0.45))
    return scene(cid, debut, fin, contenu, js)


def p_fin():
    cid, debut, fin = VIDEOS["premium"]["scenes"][6]
    t = T["premium"]
    contenu = f"""
{logo("s7", 290)}
{cache(40, 500, 1000, '<div class="t9" style="font-size:170px;text-align:center">À activer</div>', "s7-l1")}
{cache(40, 650, 1000, '<div class="t9 or" style="font-size:150px;text-align:center">à l’accueil.</div>', "s7-l2")}
{cache(40, 820, 1000, f'<p class="corps" style="font-size:38px;text-align:center">En janvier&nbsp;: 4 premières semaines offertes,<br>{QUALIF_OFFRE}</p>', "s7-l3", 20)}
{cache(40, 940, 1000, f'<div class="kick" style="text-align:center">{INFOS}</div>', "s7-l4", 20, " data-layout-allow-occlusion")}
<p id="s7-mention" class="a mention" style="left:108px;top:1020px;width:864px;padding:20px 30px;font-size:40px;text-align:center">{MENTION_P}</p>
"""
    js = (f'        tl.from("#s7-logo", {{ clipPath: "inset(0% 0% 100% 0%)", y: -30, duration: 0.45, ease: "power3.out" }}, 0.0);\n'
          + monte("s7-l1", 0.15, 0.45) + monte("s7-l2", t["accueil"] - debut, 0.45)
          + monte("s7-l3", t["offre"] - debut, 0.45, 20) + monte("s7-l4", t["offre"] - debut + 0.2, 0.45, 20)
          + f'        tl.from("#s7-mention", {{ clipPath: "inset(100% 0% 0% 0%)", duration: 0.5, ease: "power2.out" }}, 0.6);\n')
    return scene(cid, debut, fin, contenu, js)


# ---------------------------------------------------------------- index et projet
def index(cle):
    v = VIDEOS[cle]
    hotes = "\n".join(
        f'      <div id="h-{c}" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{a:g}" '
        f'data-duration="{b - a:g}" data-track-index="{1 + i % 2}" data-width="1080" data-height="1920" style="z-index:{i + 1}"></div>'
        for i, (c, a, b) in enumerate(v["scenes"]))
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
    </style>
  </head>
  <body>
    <!-- LA SALLE, janvier 2027 : « {v['nom']} », {len(v['scenes'])} scènes en coupes franches, {v['duree']:g} s, {FPS} i/s, 120 BPM -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{v['duree']:g}" data-width="1080" data-height="1920" data-fps="{FPS}">
{hotes}
      <audio id="musique" src="assets/audio/musique.wav" data-start="0" data-duration="{v['duree']:g}" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""


def ecrire(chemin, texte):
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(texte)


def projet(cle):
    nom = VIDEOS[cle]["projet"]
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
    musique = os.path.join(RACINE, "_communs", f"musique_{cle}.wav")
    if os.path.exists(musique):
        shutil.copy2(musique, os.path.join(p, "assets", "audio", "musique.wav"))
    ecrire(os.path.join(p, "hyperframes.json"), """{
  "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
  "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
  "paths": {
    "blocks": "compositions",
    "components": "compositions/components",
    "assets": "assets"
  },
  "media": {
    "autoProxy": true
  }
}
""")
    ecrire(os.path.join(p, "package.json"), f"""{{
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
    ecrire(os.path.join(p, "meta.json"), f'{{\n  "id": "lasalle-janvier-premium-{nom}",\n  "name": "lasalle-janvier-premium-{nom}",\n  "createdAt": "2026-12-16T20:45:00.000Z"\n}}\n')
    return p


def compositions(cle):
    if cle == "janvier":
        s = [j_accroche()] + [j_excuse(i) for i in range(4)] + [j_cassure(), j_offre(), j_fin()]
    else:
        s = [p_accroche(), p_posing(), p_fontaine(), p_balance(), p_cassure(), p_prix(), p_fin()]
    return {cid: html for (cid, _, _), html in zip(VIDEOS[cle]["scenes"], s)}


def main():
    for cle in VIDEOS:
        p = projet(cle)
        for f in os.listdir(os.path.join(p, "compositions")):
            os.remove(os.path.join(p, "compositions", f))
        ecrire(os.path.join(p, "index.html"), index(cle))
        for cid, html in compositions(cle).items():
            ecrire(os.path.join(p, "compositions", f"{cid}.html"), html)
        print("Écrit :", p)


if __name__ == "__main__":
    main()
