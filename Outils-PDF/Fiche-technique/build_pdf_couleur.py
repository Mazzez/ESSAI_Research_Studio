"""Construit le PDF couleur de la fiche technique à partir de son fichier Markdown.

Même gabarit que les PDF couleur des documents 03 à 10 (repris de build_doc07.py) : Fira Sans,
en-tête bleu marine, encadré de statut, pastilles de couleur du SWOT, pied de page numéroté.
Ajouts pour la fiche : la figure (SVG intégré), les sous-titres des annexes, et un saut de page
avant chaque annexe.
Usage : python3 build_pdf_couleur.py fiche.md sortie.html sortie.pdf
"""
import base64
import html
import os
import re
import sys
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

ESP = " "  # espace insécable

src, out_html, out_pdf = sys.argv[1:4]
ICI = Path(src).resolve().parent
raw = open(src, encoding="utf-8").read()
_, fm, body = raw.split("---", 2)
front = dict(re.findall(r'^(\w+): "?(.*?)"?\s*$', fm, flags=re.M))
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]
a, m, j = front["date"].split("-")
date_fr = f"{int(j)} {MOIS[int(m) - 1]} {a}"

body = re.sub(r"^# .*\n", "", body.strip() + "\n", count=1)  # le titre est dans l'en-tête
body = body.replace("\\$", "$")                               # échappement propre à pandoc
doc = markdown.markdown(body, extensions=["tables", "sane_lists"])

CLS = {"Fa": "w", "F": "f", "O": "o", "M": "m"}

# --- Tableaux : classe et largeur des colonnes selon le premier en-tête et le nombre de colonnes --
LARGEURS = {
    ("Rubrique", 2): [17, 83],
    ("Élément", 3): [20, 40, 40],
    ("Quand", 2): [23, 77],
    ("Risque", 2): [34, 66],
    ("Couche", 3): [13, 52, 35],
    ("Type de relation", 2): [33, 67],
    ("Élément", 2): [24, 76],
    ("Onglet", 2): [15, 85],
    ("Mesure", 2): [43, 57],
    ("Partie", 2): [22, 78],
    ("Acteur", 2): [22, 78],
    ("Indicateur", 3): [18, 44, 38],
    ("Signal d'alerte", 3): [37, 16, 47],
}


def classe_table(t):
    entetes = re.findall(r"<th[^>]*>(.*?)</th>", t.group(0))
    larg = LARGEURS[(html.unescape(entetes[0]), len(entetes))]
    cols = "".join(f'<col style="width:{w}%">' for w in larg)
    return t.group(0).replace("<table>", f"<table><colgroup>{cols}</colgroup>", 1)


doc = re.sub(r"<table>.*?</table>", classe_table, doc, flags=re.S)


# --- La figure : le SVG tiré du même schéma TikZ, intégré au HTML ----------------------------------
def figure(mt):
    alt, chemin = html.unescape(mt.group(1)), mt.group(2)
    svg = (ICI / chemin.replace(".png", ".svg")).read_bytes()
    num, legende = re.match(r"(Figure \d+) : (.*)", alt).groups()
    return (f'<figure><img src="data:image/svg+xml;base64,{base64.b64encode(svg).decode()}" alt="{html.escape(alt)}">'
            f"<figcaption><strong>{num}{ESP}:</strong> {html.escape(legende)}</figcaption></figure>")


doc, n = re.subn(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>', figure, doc)
assert n == 1, f"{n} figure trouvée au lieu de 1"

# --- Blocs particuliers ------------------------------------------------------------------------
doc = re.sub(r"(<h2>À retenir</h2>\s*<ul>.*?</ul>)", r'<div class="retenir">\1</div>', doc, flags=re.S)
doc = re.sub(r"<h2>Sources</h2>\s*<ul>", '<h2>Sources</h2><ul class="sources">', doc)
doc, n = re.subn(r"<h2>Annexe ", '<h2 class="annexe">Annexe ', doc)
assert n == 4, f"{n} annexes trouvées au lieu de 4"


# --- Texte : pastilles des points du SWOT, typographie française --------------------------------
def texte(s):
    s = re.sub(r"\b(Fa\d|F\d|O\d|M\d)\b",
               lambda x: f'<span class="tag {CLS["Fa" if x.group(1).startswith("Fa") else x.group(1)[0]]}">'
                         f'{x.group(1)}</span>', s)
    for _ in range(2):
        s = re.sub(r"(\d) (\d{3})\b", "\\1" + ESP + "\\2", s)
    s = re.sub(r"(\d) (Go|To|DT|VA|W|s|\$)(?![\w])", "\\1" + ESP + "\\2", s)
    s = re.sub(r"\b([Vv]ersion) (\d)", "\\1" + ESP + "\\2", s).replace("n° ", "n°" + ESP)
    s = re.sub(r" ([:;!?»%])", ESP + "\\1", s).replace("« ", "«" + ESP)
    return s


dans_lien = False
morceaux = []
for p in re.split(r"(<[^>]+>)", doc):
    if p.startswith("<a "):
        dans_lien = True
    elif p == "</a>":
        dans_lien = False
    morceaux.append(p if p.startswith("<") or dans_lien else texte(p))
doc = "".join(morceaux)


def typo(s):
    return re.sub(r" ([:;!?»%])", ESP + "\\1", s).replace("« ", "«" + ESP)


CSS = """
@page { size: A4; }
:root { --navy:#1f3a5f; --ink:#1d2330; --muted:#5b6475; --line:#d9dee7; --soft:#f3f5f9;
        --f:#1f7a45; --w:#b35c00; --o:#1f5fa8; --m:#b42318; }
* { box-sizing: border-box; }
html { font-family: 'Fira Sans', 'DejaVu Sans', sans-serif; font-size: 10.3pt; line-height: 1.38;
       color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; }
.cover { border-bottom: 2pt solid var(--navy); padding-bottom: 4mm; margin-bottom: 1mm; }
.kicker { font-size: 8.5pt; letter-spacing: .05em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
h1 { font-size: 21pt; line-height: 1.15; margin: 2mm 0 1.2mm; color: var(--navy); font-weight: 800; text-wrap: balance; }
.sub { font-size: 10.5pt; font-weight: 500; }
.meta { font-size: 9.2pt; color: var(--muted); margin-top: 1mm; }
.status { margin-top: 2.5mm; font-size: 9.2pt; background: var(--soft); border-left: 3pt solid var(--navy);
          padding: 1.8mm 3mm; border-radius: 0 1.5mm 1.5mm 0; }
h2 { font-size: 13.5pt; color: var(--navy); margin: 4.6mm 0 1.8mm; font-weight: 800; break-after: avoid; }
h2.annexe { break-before: page; margin-top: 0; font-size: 15pt; border-bottom: 1.2pt solid var(--navy);
            padding-bottom: 1.5mm; }
h3 { font-size: 11pt; color: var(--navy); margin: 4.5mm 0 1.5mm; font-weight: 700; break-after: avoid; }
p { margin: 1.2mm 0; }
ul, ol { padding-left: 5.5mm; margin: 1.2mm 0; }
li { margin: 0.6mm 0; }
strong { font-weight: 700; }
a { color: var(--navy); text-decoration: none; overflow-wrap: anywhere; }
figure { margin: 3mm 0 2.5mm; break-inside: avoid; text-align: center; }
figure img { width: 100%; }
figcaption { font-size: 9pt; color: var(--muted); margin-top: 1.5mm; }
figcaption strong { color: var(--ink); }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 9.2pt; line-height: 1.32; margin: 2mm 0;
        break-inside: avoid; }
thead { display: table-header-group; }
th { background: var(--navy); color: #fff; text-align: left; font-weight: 700; padding: 1mm 2mm; font-size: 9pt; }
td { padding: 1mm 2mm; vertical-align: top; border-bottom: .6pt solid var(--line); }
tr { break-inside: avoid; }
.tag { display: inline-block; min-width: 6.2mm; text-align: center; font-weight: 700; font-size: 8.2pt;
       line-height: 1.5; padding: 0 1.3mm; border-radius: 1.2mm; color: #fff; margin: 0 .3mm; }
.tag.f { background: var(--f); } .tag.w { background: var(--w); }
.tag.o { background: var(--o); } .tag.m { background: var(--m); }
.retenir { break-inside: avoid; }
.retenir ul { background: var(--soft); border-radius: 2mm; padding: 2mm 4mm 2mm 9mm; }
ul.sources { font-size: 9pt; color: var(--muted); }
"""

meta = (f"Équipe : {html.escape(front['equipe'])} · Enseignante : {html.escape(front['encadrement'])}"
        f" · {date_fr} · {html.escape(front['reference'])}")
page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(front["titre"])}</title>
<style>{CSS}</style></head><body>
<header class="cover">
  <div class="kicker">ESSAI Learning · Fiche technique</div>
  <h1>Fiche technique de ESSAI Research Studio</h1>
  <div class="sub">{typo("Assistant de recherche documentaire de l'ESSAI · " + html.escape(front["projet"]))}</div>
  <div class="meta">{typo(meta)}</div>
  <div class="status">{typo(html.escape(front["statut"]))}</div>
</header>
{doc}
</body></html>"""
open(out_html, "w", encoding="utf-8").write(page)

FOOTER = """<div style="width:100%; padding:0 16mm; font-family:'Fira Sans','DejaVu Sans',sans-serif; font-size:7.5pt;
color:#7a8294; display:flex; justify-content:space-between;">
<span>ESSAI Learning · Fiche technique · ESSAI Research Studio</span>
<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    pg = browser.new_page()
    pg.set_content(page, wait_until="load")
    pg.evaluate("document.fonts.ready")
    pg.pdf(path=out_pdf, format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<div></div>", footer_template=FOOTER,
           margin={"top": "15mm", "bottom": "17mm", "left": "16mm", "right": "16mm"})
    browser.close()
print("ok")
