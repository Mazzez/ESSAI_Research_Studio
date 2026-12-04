"""Construit le PDF de l'analyse des 5 forces de Porter à partir du fichier Markdown.

Usage : python3 build_pdf_porter.py <entree.md> <sortie.html> <sortie.pdf>
Même mise en page que le PDF du PESTEL (styles repris de build_pdf_pestel.py) ;
le contenu vient tel quel du .md.
Script repris de la discussion du 19 novembre 2026 (état final du PDF du 04).
Le schéma (porter_schema.svg) se fait avec make_schema_porter.py, dans le même dossier.
"""
import html
import re
import sys
from pathlib import Path

import markdown
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
src_md, out_html, out_pdf = sys.argv[1], sys.argv[2], sys.argv[3]
text = open(src_md, encoding="utf-8").read()

# --- 1. En-tête YAML et sections ---------------------------------------------
fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
front = {}
for line in fm_match.group(1).splitlines():
    k, v = line.split(":", 1)
    front[k.strip()] = v.strip().strip('"')
body = text[fm_match.end():]

sections = {}
for p in re.split(r"^## ", body, flags=re.M)[1:]:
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


def inline_md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_block(s):
    out = markdown.markdown(re.sub(r"\[(\d+)\]", r"@@REF\1@@", s), extensions=["tables"])
    return re.sub(r"@@REF(\d+)@@", r'<a class="ref" href="#src-\1">[\1]</a>', out)


BADGES = {
    "O fort": "b-of", "O moyen": "b-om", "O + M": "b-mix",
    "M fort": "b-mf", "M moyen": "b-mm", "M faible": "b-low",
}
INT = {"forte": "i-forte", "moyenne": "i-moyenne", "faible": "i-faible"}


def style_forces(h):
    # Numéro de la force dans une pastille
    h = re.sub(r"<h3>(\d\.\d) (.*?)</h3>", r'<h3><span class="num">\1</span>\2</h3>', h)
    # Phrase « Le cours regarde… » sous le titre
    h = re.sub(r"(</h3>\s*)<p><em>(.*?)</em></p>", r'\1<p class="cours">\2</p>', h)
    # Largeur des colonnes
    h = h.replace("<table>", '<table><colgroup><col class="c1"><col class="c2">'
                             '<col class="c3"></colgroup>')

    def badge(m):
        cls = BADGES.get(m.group(1))
        if not cls:
            return m.group(0)
        return f'<td class="om"><span class="badge {cls}">{m.group(1)}</span></td>'
    h = re.sub(r"<td><strong>(.*?)</strong></td>", badge, h)

    # Ligne « Intensité : … » à la fin de chaque force
    def intensite(m):
        level, rest = m.group(1), m.group(3)
        return (f'<p class="intensite"><span class="int {INT[level]}">Intensité : {level}</span>'
                f'{rest}</p>')
    h = re.sub(r"<p><strong>Intensité : (forte|moyenne|faible)([.,]?)</strong>(.*?)</p>",
               intensite, h, flags=re.S)
    return h


def style_bilan(h):
    h = h.replace("<table>", '<table class="bilan"><colgroup><col class="b1"><col class="b2">'
                             '<col class="b3"></colgroup>')
    h = re.sub(r"<td><strong>(Forte|Moyenne|Faible)</strong></td>",
               lambda m: f'<td class="om"><span class="int {INT[m.group(1).lower()]}">'
                         f'{m.group(1)}</span></td>', h)
    h = h.replace("<p><strong>Ce que Porter nous apprend :</strong>",
                  '<p class="lecon"><strong>Ce que Porter nous apprend :</strong>')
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
    out = []
    for c in cards:
        kind = "o" if c["title"].startswith("Opportun") else "m"
        lis = "".join(f'<li>{t} <span class="w w-{w}">{w}</span></li>' for t, w in c["items"])
        out.append(f'<div class="card {kind}"><h4>{c["title"]}</h4><ol>{lis}</ol></div>')
    return '<div class="synth">' + "".join(out) + "</div>"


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
    ("2. Les cinq forces", "forces"),
    ("3. Bilan : l'intensité des cinq forces", "bilan"),
    ("4. Synthèse pour le SWOT", "synthese"),
    ("5. À vérifier sur le terrain", "terrain"),
    ("À retenir", "retenir"),
    ("Sources", "sources"),
]
missing = [t for t, _ in order if t not in sections]
assert not missing, f"Sections absentes : {missing}"

blocks = []
for title, key in order:
    content = sections[title]
    if key == "forces":
        schema = open(HERE / "porter_schema.svg", encoding="utf-8").read()
        inner = ('<figure class="schema">' + schema +
                 '<figcaption>Figure 1 — Les cinq forces de Porter autour de Research Studio, '
                 'avec leur intensité</figcaption></figure>' + style_forces(md_block(content)))
    elif key == "bilan":
        inner = style_bilan(md_block(content))
    elif key == "synthese":
        inner = synthese(content)
    elif key == "sources":
        inner = sources(content)
    else:
        inner = md_block(content)
    blocks.append(f'<section class="{key}"><h2>{html.escape(title)}</h2>{inner}</section>')

doc_body = typo("\n".join(blocks))

serie, numero, _ = re.match(r"(.*?) — (\d+)\. (.*)", front["titre"]).groups()
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
a, mo, j = front["date"].split("-")
date_txt = f"{int(j)} {MOIS[int(mo) - 1]} {a}"
TITRE = "Analyse des 5 forces de Porter — ESSAI Research Studio"

base_css = re.search(r'CSS = """(.*?)"""', open(HERE / "build_pdf_pestel.py", encoding="utf-8").read(),
                     re.S).group(1)
CSS = base_css + """
h3 .num { display: inline-flex; height: 6.8mm; padding: 0 1.8mm; border-radius: 1.4mm;
          background: var(--navy); color: #fff; align-items: center; justify-content: center;
          font-weight: 800; font-size: 10.5pt; }
p.cours { font-size: 9.3pt; color: var(--muted); font-style: italic; margin: 0 0 2.2mm;
          break-after: avoid; break-inside: avoid; }
h1 { text-wrap: balance; }
p.intensite { margin: 2.2mm 0 1mm; font-size: 10pt; background: var(--soft); border-radius: 1.5mm;
              padding: 2mm 3mm; break-inside: avoid; break-before: avoid; }
.int { display: inline-block; padding: .6mm 2.4mm; border-radius: 10pt; font-weight: 700;
       font-size: 8.8pt; margin-right: 1.8mm; white-space: nowrap; }
.i-forte { background: #f8d6d2; color: #8f1d17; }
.i-moyenne { background: #fff0d1; color: #7a4b00; }
.i-faible { background: #d4eedd; color: #14532d; }
table.bilan col.b1 { width: 27%; } table.bilan col.b2 { width: 15%; } table.bilan col.b3 { width: 58%; }
table.bilan { break-inside: avoid; }
table.bilan td.om { text-align: left; }
p.lecon { margin-top: 3mm; background: #eaf1fb; border-left: 3pt solid var(--navy);
          border-radius: 0 2mm 2mm 0; padding: 2.5mm 3.5mm; break-inside: avoid; }
section.sources { break-before: page; }
"""

page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>{TITRE}</title>
<style>{CSS}</style></head>
<body>
<header class="cover">
  <div class="kicker">{html.escape(serie)} · Document {numero}</div>
  <h1>{TITRE.replace(" — ", NBSP + "—<br>")}</h1>
  <div class="sub">{html.escape(front["projet"])}</div>
  <div class="meta">Équipe : {html.escape(front["equipe"])} · {date_txt}</div>
  <div class="status">{html.escape(front["statut"])}</div>
</header>
{doc_body}
</body></html>"""
open(out_html, "w", encoding="utf-8").write(page)

FOOTER = """<div style="width:100%; padding:0 16mm; font-family:'Fira Sans','DejaVu Sans',sans-serif; font-size:7.5pt;
color:#7a8294; display:flex; justify-content:space-between;">
<span>ESSAI Learning · Analyse des 5 forces de Porter · ESSAI Research Studio</span>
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
