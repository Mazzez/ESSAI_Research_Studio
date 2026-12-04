"""Construit le PDF du document 07 (vision et mission) à partir de son fichier Markdown.

Même gabarit que les PDF des documents 03 à 05 et des propositions : Fira Sans, en-tête bleu marine,
encadré de statut, pastilles de couleur du SWOT, pied de page numéroté.
Usage : python3 build_doc07.py doc.md sortie.html sortie.pdf
Script repris de la discussion du 24 novembre 2026 (état final du PDF du 07).
"""
import html
import os
import re
import sys

import markdown
from playwright.sync_api import sync_playwright

ESP = os.environ.get("ESP07", "\u00a0")   # espace insécable (U+00A0) : vérifié identique au PDF d'origine

src, out_html, out_pdf = sys.argv[1:4]
raw = open(src, encoding="utf-8").read()
_, fm, body = raw.split("---", 2)
front = dict(re.findall(r'^(\w+): "?(.*?)"?\s*$', fm, flags=re.M))
num, titre_court = re.match(r".* — (\d+)\. (.*)", front["titre"]).groups()
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
        "novembre", "décembre"]
a, m, j = front["date"].split("-")
date_fr = f"{int(j)} {MOIS[int(m) - 1]} {a}"

body = re.sub(r"^# .*\n", "", body.strip() + "\n", count=1)  # le titre est dans l'en-tête
doc = markdown.markdown(body, extensions=["tables", "sane_lists"])

CLS = {"Fa": "w", "F": "f", "O": "o", "M": "m"}

# --- Tableaux : classe et largeur des colonnes selon les en-têtes -------------------------------
LARGEURS = {
    "Les mots de la vision": ("mots", [26, 46, 28]),
    "Les mots de la mission": ("mots", [26, 46, 28]),
    "Vérification": ("verif", [30, 70]),
    "Proposition": ("trace", [18, 55, 27]),
}


def classe_table(t):
    entete = re.search(r"<th[^>]*>(.*?)</th>", t.group(0)).group(1)
    cls, larg = LARGEURS[entete]
    cols = "".join(f'<col style="width:{w}%">' for w in larg)
    return t.group(0).replace("<table>", f'<table class="{cls}"><colgroup>{cols}</colgroup>', 1)


doc = re.sub(r"<table>.*?</table>", classe_table, doc, flags=re.S)

# --- Blocs particuliers ------------------------------------------------------------------------
doc = re.sub(r"<p><em>(.*?)</em></p>", r'<p class="cours">\1</p>', doc)            # notes « Le cours : … »
doc = re.sub(r"(?<!<blockquote>\n)<p><strong>([^<]*)</strong></p>", r'<p class="soustitre">\1</p>', doc)  # petits titres
doc = doc.replace("<p><strong>Piste", '<p class="piste"><strong>Piste')
doc = re.sub(r"<td><strong>Retenue</strong>", '<td><span class="dec ok">Retenue</span>', doc)
doc = doc.replace("<td>Non retenue</td>", '<td><span class="dec non">Non retenue</span></td>')
doc = re.sub(r"<strong>(Fa|F|O|M)</strong> \(",                                     # légende F, Fa, O, M
             lambda x: f'<span class="tag {CLS[x.group(1)]}">{x.group(1)}</span> (', doc)
doc = re.sub(r"(<h2>À retenir</h2>\s*<ul>.*?</ul>)", r'<div class="retenir">\1</div>', doc, flags=re.S)
doc = re.sub(r"<h2>Sources</h2>\s*<ul>", '<h2>Sources</h2><ul class="sources">', doc)


# --- Texte : pastilles des points du SWOT, typographie française --------------------------------
def texte(s):
    s = re.sub(r"\b(Fa\d|F\d|O\d|M\d)\b",
               lambda x: f'<span class="tag {CLS["Fa" if x.group(1).startswith("Fa") else x.group(1)[0]]}">'
                         f'{x.group(1)}</span>', s)
    s = re.sub(r" ([:;!?»%])", ESP + "\\1", s).replace("« ", "«" + ESP)
    return s.replace("ᵉ", "<sup>e</sup>")


doc = "".join(p if p.startswith("<") else texte(p) for p in re.split(r"(<[^>]+>)", doc))


def typo(s):
    return re.sub(r" ([:;!?»%])", ESP + "\\1", s).replace("« ", "«" + ESP)


CSS = """
@page { size: A4; }
:root { --navy:#1f3a5f; --ink:#1d2330; --muted:#5b6475; --line:#d9dee7; --soft:#f3f5f9;
        --f:#1f7a45; --w:#b35c00; --o:#1f5fa8; --m:#b42318; }
* { box-sizing: border-box; }
html { font-family: 'Fira Sans', 'DejaVu Sans', sans-serif; font-size: 11pt; line-height: 1.45;
       color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; }
.cover { border-bottom: 2pt solid var(--navy); padding-bottom: 4.5mm; margin-bottom: 2mm; }
.kicker { font-size: 8.5pt; letter-spacing: .05em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
h1 { font-size: 22pt; line-height: 1.15; margin: 2mm 0 1.5mm; color: var(--navy); font-weight: 800; text-wrap: balance; }
.sub { font-size: 10.5pt; font-weight: 500; }
.meta { font-size: 9.5pt; color: var(--muted); margin-top: 1mm; }
.status { margin-top: 3mm; font-size: 9.5pt; background: var(--soft); border-left: 3pt solid var(--navy);
          padding: 2mm 3mm; border-radius: 0 1.5mm 1.5mm 0; }
h2 { font-size: 14pt; color: var(--navy); margin: 7mm 0 2.5mm; font-weight: 800; break-after: avoid; }
p { margin: 1.5mm 0; }
ul { padding-left: 5.5mm; margin: 1.5mm 0; }
li { margin: 1.1mm 0; }
strong { font-weight: 700; }
sup { font-size: .68em; line-height: 0; vertical-align: super; }
p.cours { font-size: 9.3pt; color: var(--muted); font-style: italic; margin: 0 0 2.2mm; break-after: avoid; }
p.soustitre { font-weight: 700; color: var(--navy); margin: 4.5mm 0 1.2mm; break-after: avoid; }
p.piste { background: var(--soft); border-left: 3pt solid var(--navy); padding: 2.2mm 3.5mm;
          border-radius: 0 1.5mm 1.5mm 0; margin: 3.5mm 0; break-inside: avoid; }
blockquote { margin: 3mm 0 2.5mm; padding: 3.2mm 4.5mm; background: #eef3f9; border-left: 3.5pt solid var(--navy);
             border-radius: 0 2mm 2mm 0; break-inside: avoid; }
blockquote p { margin: 0; font-size: 13pt; line-height: 1.38; color: var(--navy); }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 9.8pt; line-height: 1.36; margin: 2.5mm 0; }
thead { display: table-header-group; }
th { background: var(--navy); color: #fff; text-align: left; font-weight: 700; padding: 1.5mm 2.2mm; font-size: 9pt; }
td { padding: 1.8mm 2.2mm; vertical-align: top; border-bottom: .6pt solid var(--line); }
tr { break-inside: avoid; }
table.verif td strong { color: var(--f); }
.tag { display: inline-block; min-width: 6.2mm; text-align: center; font-weight: 700; font-size: 8.2pt;
       line-height: 1.5; padding: 0 1.3mm; border-radius: 1.2mm; color: #fff; margin: 0 .3mm; }
.tag.f { background: var(--f); } .tag.w { background: var(--w); }
.tag.o { background: var(--o); } .tag.m { background: var(--m); }
.dec { display: inline-block; font-size: 8.4pt; font-weight: 700; padding: 0 1.8mm; border-radius: 6pt; line-height: 1.55; }
.dec.ok { background: var(--f); color: #fff; }
.dec.non { border: .6pt solid var(--muted); color: var(--muted); }
.retenir { break-inside: avoid; }
.retenir ul { background: var(--soft); border-radius: 2mm; padding: 2.2mm 4mm 2.2mm 9mm; }
ul.sources { font-size: 9.3pt; color: var(--muted); }
"""

page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(front["titre"])}</title>
<style>{CSS}</style></head><body>
<header class="cover">
  <div class="kicker">ESSAI Learning · Document {num}</div>
  <h1>{typo(html.escape(titre_court))}</h1>
  <div class="sub">{typo(html.escape(front["projet"]))}</div>
  <div class="meta">{typo("Équipe : " + html.escape(front["equipe"]))} · {date_fr}</div>
  <div class="status">{typo(html.escape(front["statut"]))}</div>
</header>
{doc}
</body></html>"""
open(out_html, "w", encoding="utf-8").write(page)

FOOTER = """<div style="width:100%; padding:0 16mm; font-family:'Fira Sans','DejaVu Sans',sans-serif; font-size:7.5pt;
color:#7a8294; display:flex; justify-content:space-between;">
<span>ESSAI Learning · Vision et mission · ESSAI Research Studio</span>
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
