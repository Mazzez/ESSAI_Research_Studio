"""Construit le PDF de l'analyse PESTEL à partir du fichier Markdown.

Usage : python3 build_pdf_pestel.py <entree.md> <sortie.html> <sortie.pdf>
Le contenu vient tel quel du .md ; seule la mise en page est ajoutée.
Script repris de la discussion du 18 novembre 2026 (build_pdf.py, état final du PDF du 03).
Le schéma (pestel_schema.svg) se fait avec make_schema.py, dans le même dossier.
"""
import html
import re
import sys

import markdown
from pathlib import Path
from playwright.sync_api import sync_playwright

src_md, out_html, out_pdf = sys.argv[1], sys.argv[2], sys.argv[3]
text = open(src_md, encoding="utf-8").read()

# --- 1. En-tête YAML -------------------------------------------------------
fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
front = {}
for line in fm_match.group(1).splitlines():
    k, v = line.split(":", 1)
    front[k.strip()] = v.strip().strip('"')
body = text[fm_match.end():]

# --- 2. Découpage en sections "## " ---------------------------------------
parts = re.split(r"^## ", body, flags=re.M)
sections = {}
for p in parts[1:]:
    title, _, content = p.partition("\n")
    sections[title.strip()] = content.strip()


NBSP = " "


def typo(s):
    """Espaces insécables (guillemets, deux-points, nombres et unités), hors balises."""
    parts = re.split(r"(<[^>]+>)", s)
    for i, t in enumerate(parts):
        if t.startswith("<"):
            continue
        t = t.replace("« ", "«" + NBSP).replace(" »", NBSP + "»")
        t = re.sub(r" ([:;?!])", NBSP + r"\1", t)
        t = re.sub(r"(\d) (?=\d{3}\b)", r"\1" + NBSP, t)
        t = re.sub(r"(\d) (%|DT|MW|TWh|kWh|\$|h\b)", r"\1" + NBSP + r"\2", t)
        t = t.replace("n° ", "n°" + NBSP)
        parts[i] = t
    return "".join(parts)


def refs_to_tokens(s):
    return re.sub(r"\[(\d+)\]", r"@@REF\1@@", s)


def tokens_to_links(s):
    return re.sub(r"@@REF(\d+)@@", r'<a class="ref" href="#src-\1">[\1]</a>', s)


def inline_md(s):
    """Gras, italique et références pour une ligne simple."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_block(s):
    out = markdown.markdown(refs_to_tokens(s), extensions=["tables"])
    return tokens_to_links(out)


BADGES = {
    "O fort": "b-of", "O moyen": "b-om", "O + M": "b-mix",
    "M fort": "b-mf", "M moyen": "b-mm", "M faible": "b-low", "faible": "b-low",
}


def style_factors(h):
    # Lettre du facteur dans un carré
    h = re.sub(r"<h3>([PESTL]) — (.*?)</h3>",
               r'<h3><span class="letter">\1</span>\2</h3>', h)
    # Largeur des colonnes
    h = h.replace("<table>", '<table><colgroup><col class="c1"><col class="c2">'
                             '<col class="c3"></colgroup>')

    # Pastilles O / M
    def badge(m):
        label = m.group(1)
        cls = BADGES.get(label)
        if not cls:
            return m.group(0)
        return f'<td class="om"><span class="badge {cls}">{label}</span></td>'
    h = re.sub(r"<td><strong>(.*?)</strong></td>", badge, h)
    return h


def synthese(s):
    """Deux cartes : Opportunités / Menaces."""
    cards, current = [], None
    for line in s.splitlines():
        line = line.strip()
        if not line:
            continue
        m_title = re.fullmatch(r"\*\*(.+?)\*\*", line)
        if m_title:
            current = {"title": m_title.group(1), "items": []}
            cards.append(current)
            continue
        m_item = re.match(r"\d+\.\s+(.*?)\s+—\s+\*(fort|moyen|faible)\*$", line)
        if m_item and current is not None:
            current["items"].append((inline_md(m_item.group(1)), m_item.group(2)))
            continue
        raise ValueError(f"Ligne de synthèse non reconnue : {line}")
    html_cards = []
    for c in cards:
        kind = "o" if c["title"].startswith("Opportun") else "m"
        lis = "".join(
            f'<li>{txt} <span class="w w-{w}">{w}</span></li>' for txt, w in c["items"])
        html_cards.append(f'<div class="card {kind}"><h4>{c["title"]}</h4><ol>{lis}</ol></div>')
    return '<div class="synth">' + "".join(html_cards) + "</div>"


def sources(s):
    lis = []
    for line in s.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"(\d+)\.\s+(.*?)\s+(https?://\S+)$", line)
        if not m:
            raise ValueError(f"Source non reconnue : {line}")
        n, desc, url = m.groups()
        lis.append(f'<li id="src-{n}">{inline_md(desc)} '
                   f'<a href="{html.escape(url)}">{html.escape(url)}</a></li>')
    return "<ol>" + "".join(lis) + "</ol>"


order = [
    ("1. Le cadre", "cadre"),
    ("2. Les six facteurs", "facteurs"),
    ("3. Synthèse pour le SWOT", "synthese"),
    ("4. À vérifier sur le terrain", "terrain"),
    ("À retenir", "retenir"),
    ("Sources", "sources"),
]
missing = [t for t, _ in order if t not in sections]
assert not missing, f"Sections absentes : {missing}"

blocks = []
for title, key in order:
    content = sections[title]
    if key == "facteurs":
        schema = open(Path(__file__).with_name("pestel_schema.svg"), encoding="utf-8").read()
        inner = ('<figure class="schema">' + schema +
                 '<figcaption>Figure 1 — Les six facteurs extérieurs qui agissent sur Research Studio</figcaption>'
                 '</figure>' + style_factors(md_block(content)))
    elif key == "synthese":
        inner = synthese(content)
    elif key == "sources":
        inner = sources(content)
    else:
        inner = md_block(content)
    blocks.append(f'<section class="{key}"><h2>{html.escape(title)}</h2>{inner}</section>')

doc_body = "\n".join(blocks)
doc_body = typo(doc_body).replace("ᵉ", "<sup>e</sup>")

titre = front["titre"]
m_t = re.match(r"(.*?) — (\d+)\. (.*)", titre)
serie, numero, intitule = m_t.groups()

CSS = """
@page { size: A4; }
:root { --navy:#1f3a5f; --ink:#1d2330; --muted:#5b6475; --line:#d9dee7; --soft:#f3f5f9; }
* { box-sizing: border-box; }
html { font-family: 'Fira Sans', 'DejaVu Sans', sans-serif; font-size: 11pt; line-height: 1.45;
       color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; }
.cover { border-bottom: 2pt solid var(--navy); padding-bottom: 4.5mm; margin-bottom: 2mm; }
.kicker { font-size: 8.5pt; letter-spacing: .05em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
h1 { font-size: 22pt; line-height: 1.15; margin: 2mm 0 1.5mm; color: var(--navy); font-weight: 800; }
.sub { font-size: 10.5pt; font-weight: 500; }
.meta { font-size: 9.5pt; color: var(--muted); margin-top: 1mm; }
.status { margin-top: 3mm; font-size: 9.5pt; background: var(--soft); border-left: 3pt solid var(--navy);
          padding: 2mm 3mm; border-radius: 0 1.5mm 1.5mm 0; }
h2 { font-size: 14pt; color: var(--navy); margin: 7mm 0 2.5mm; font-weight: 800; break-after: avoid; }
h3 { font-size: 12pt; margin: 5.5mm 0 2mm; display: flex; align-items: center; gap: 2.5mm;
     font-weight: 700; break-after: avoid; }
h3 .letter { display: inline-flex; width: 6.8mm; height: 6.8mm; border-radius: 1.4mm; background: var(--navy);
             color: #fff; align-items: center; justify-content: center; font-weight: 800; font-size: 11pt; }
p { margin: 1.5mm 0; }
ul, ol { padding-left: 5.5mm; margin: 1.5mm 0; }
li { margin: 1.1mm 0; }
strong { font-weight: 700; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 9.8pt; line-height: 1.36; }
col.c1 { width: 47%; } col.c2 { width: 39%; } col.c3 { width: 14%; }
thead { display: table-header-group; }
th { background: var(--navy); color: #fff; text-align: left; font-weight: 700; padding: 1.5mm 2.2mm; font-size: 9pt; }
td { padding: 1.8mm 2.2mm; vertical-align: top; border-bottom: .6pt solid var(--line); }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #f8f9fb; }
td.om { text-align: center; vertical-align: middle; }
.badge { display: inline-block; padding: .8mm 2.2mm; border-radius: 10pt; font-weight: 700; font-size: 8.6pt; white-space: nowrap; }
.b-of  { background: #d4eedd; color: #14532d; }
.b-om  { background: #e9f6ee; color: #1e6b3d; }
.b-mix { background: #fff0d1; color: #7a4b00; }
.b-mf  { background: #f8d6d2; color: #8f1d17; }
.b-mm  { background: #fcebe9; color: #9c2f28; }
.b-low { background: #eef0f3; color: #5b6475; }
a { color: #2a5d9f; text-decoration: none; }
a.ref { color: #6b7385; font-size: 8pt; font-weight: 500; white-space: nowrap; }
.synth { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; break-inside: avoid; }
.card { border: .8pt solid var(--line); border-radius: 2mm; padding: 3mm 3.5mm 2mm; }
.card.o { border-top: 3pt solid #1e7a46; }
.card.m { border-top: 3pt solid #b4372f; }
.card h4 { margin: 0 0 1.5mm; font-size: 11.5pt; }
.card.o h4 { color: #1e6b3d; } .card.m h4 { color: #9c2f28; }
.card ol { font-size: 10pt; line-height: 1.4; }
.w { display: inline-block; font-size: 7.6pt; font-weight: 700; padding: .2mm 1.6mm; border-radius: 8pt;
     margin-left: .8mm; vertical-align: 1px; }
.w-fort { background: var(--navy); color: #fff; }
.w-moyen { background: #e3e7ee; color: var(--ink); }
.w-faible { background: #f1f2f4; color: var(--muted); }
section.terrain ul { background: var(--soft); border-radius: 2mm; padding: 2.5mm 4mm 2.5mm 9mm; break-inside: avoid; }
section.sources ol { font-size: 8.3pt; line-height: 1.35; padding-left: 6mm; }
section.sources li { margin: .9mm 0; break-inside: avoid; }
section.sources a { word-break: break-all; color: #3d6aa8; }
section.retenir { break-inside: avoid; }
section.retenir ul { background: #eaf1fb; border-left: 3pt solid var(--navy); border-radius: 0 2mm 2mm 0;
                     padding: 3mm 4mm 3mm 9mm; }
sup { font-size: .7em; line-height: 0; }
figure.schema { margin: 1mm 0 3mm; break-inside: avoid; }
figure.schema svg { display: block; width: 88%; height: auto; margin: 0 auto; }
figure.schema figcaption { text-align: center; font-size: 9pt; color: var(--muted); margin-top: 1.5mm; }
"""

page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>Analyse PESTEL — ESSAI Research Studio</title>
<style>{CSS}</style></head>
<body>
<header class="cover">
  <div class="kicker">{html.escape(serie)} · Document {numero}</div>
  <h1>Analyse PESTEL — ESSAI Research Studio</h1>
  <div class="sub">{html.escape(front["projet"])}</div>
  <div class="meta">Équipe : {html.escape(front["equipe"])} · 18 novembre 2026</div>
  <div class="status">{html.escape(front["statut"])}</div>
</header>
{doc_body}
</body></html>"""

open(out_html, "w", encoding="utf-8").write(page)

FOOTER = """<div style="width:100%; padding:0 16mm; font-family:'Fira Sans','DejaVu Sans',sans-serif; font-size:7.5pt;
color:#7a8294; display:flex; justify-content:space-between;">
<span>ESSAI Learning · Analyse PESTEL · ESSAI Research Studio</span>
<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    pg = browser.new_page()
    pg.set_content(page, wait_until="load")
    pg.pdf(path=out_pdf, format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<div></div>", footer_template=FOOTER,
           margin={"top": "15mm", "bottom": "17mm", "left": "16mm", "right": "16mm"})
    browser.close()
print("ok")
