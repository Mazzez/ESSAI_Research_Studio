"""Construit le PDF du diagnostic interne à partir du fichier Markdown.

Usage : python3 build_pdf_diag.py <entree.md> <sortie.html> <sortie.pdf>
Le contenu vient tel quel du .md ; seule la mise en page est ajoutée
(même gabarit que les PDF du PESTEL et de Porter).
Script repris de la discussion du 22 novembre 2026 (état final du PDF du 05).
"""
import html
import math
import re
import sys

import markdown
from playwright.sync_api import sync_playwright

src_md, out_html, out_pdf = sys.argv[1], sys.argv[2], sys.argv[3]
text = open(src_md, encoding="utf-8").read()

# --- 1. En-tête YAML ---------------------------------------------------------
fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
front = {}
for line in fm.group(1).splitlines():
    k, v = line.split(":", 1)
    front[k.strip()] = v.strip().strip('"')
body = text[fm.end():]

# --- 2. Découpage en sections "## " -------------------------------------------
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
        t = re.sub(r"(\d) (%|DT|Go|h\b)", r"\1" + NBSP + r"\2", t)
        parts[i] = t
    return "".join(parts)


def inline_md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_block(s):
    return markdown.markdown(s, extensions=["tables"])


BADGES = {
    "+ fort": "b-of", "+ moyen": "b-om", "+ faible": "b-low",
    "− fort": "b-mf", "− moyen": "b-mm", "− faible": "b-low",
    "Solide": "b-of", "Moyenne": "b-mix", "Fragile": "b-mf",
}


def badges(h):
    def rep(m):
        cls = BADGES.get(m.group(1))
        if not cls:
            return m.group(0)
        return f'<td class="om"><span class="badge {cls}">{m.group(1)}</span></td>'
    return re.sub(r"<td><strong>([^<]*)</strong></td>", rep, h)


def colgroup(h, cls, n):
    cols = "".join(f'<col class="c{i}">' for i in range(1, n + 1))
    return h.replace("<table>", f'<table class="{cls}"><colgroup>{cols}</colgroup>')


# --- 3. Le schéma : les sept fonctions et leur bilan --------------------------
TITRE_BILAN = "3. Bilan : la solidité de chaque fonction"
bilan_items = re.findall(r"^\| ([^|*]+?) \| \*\*(Solide|Moyenne|Fragile)\*\* \|", sections[TITRE_BILAN], re.M)
assert len(bilan_items) == 7, bilan_items
COULEURS = {"Solide": ("#1e7a46", "#d4eedd", "#14532d"),
            "Moyenne": ("#c08a1e", "#fff0d1", "#7a4b00"),
            "Fragile": ("#b4372f", "#f8d6d2", "#8f1d17")}


def schema(items):
    W, H, cx, cy, rx, ry, BW, BH = 1000, 440, 500, 220, 372, 152, 236, 72
    lignes, cases = [], []
    for k, (nom, bilan) in enumerate(items):
        a = math.radians(-90 + k * 360 / len(items))
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        lignes.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#c9d1dd" stroke-width="2"/>')
        trait, fond, encre = COULEURS[bilan]
        cases.append(
            f'<rect x="{x - BW / 2:.1f}" y="{y - BH / 2:.1f}" width="{BW}" height="{BH}" rx="10" '
            f'fill="#ffffff" stroke="{trait}" stroke-width="2.2"/>'
            f'<text x="{x:.1f}" y="{y - 7:.1f}" text-anchor="middle" font-size="16" font-weight="700" '
            f'fill="#1d2330">{html.escape(nom)}</text>'
            f'<rect x="{x - 46:.1f}" y="{y + 5:.1f}" width="92" height="22" rx="11" fill="{fond}"/>'
            f'<text x="{x:.1f}" y="{y + 20.5:.1f}" text-anchor="middle" font-size="12.5" font-weight="700" '
            f'fill="{encre}">{bilan}</text>')
    centre = (f'<circle cx="{cx}" cy="{cy}" r="88" fill="#1f3a5f"/>'
              f'<text x="{cx}" y="{cy - 5}" text-anchor="middle" font-size="19" font-weight="800" '
              f'fill="#ffffff">Research Studio</text>'
              f'<text x="{cx}" y="{cy + 18}" text-anchor="middle" font-size="13" fill="#dbe4f0">diagnostic interne</text>')
    haut, bas = cy - ry - BH / 2 - 6, cy + ry * math.sin(math.radians(-90 + 2 * 360 / 7 + 360 / 7)) + BH / 2 + 6
    svg = (f'<svg viewBox="0 {haut:.0f} {W} {bas - haut:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" '
           f'font-family="Fira Sans, DejaVu Sans, sans-serif">' + "".join(lignes) + centre + "".join(cases) + "</svg>")
    return ('<figure class="schema">' + svg + '<figcaption>Figure 1 — Les sept fonctions de Research Studio '
            'et le bilan de chacune (voir la partie 3)</figcaption></figure>')


# --- 4. Mise en forme des sections ---------------------------------------------
def cadre(s):
    h = md_block(s)
    h = h.replace("<p><strong>Les fonctions du cours", '<p class="tabtitle"><strong>Les fonctions du cours', 1)
    return colgroup(h, "corr", 2)


def fonctions(s):
    chunks = re.split(r"^### ", s, flags=re.M)
    assert chunks[0].strip() == "", chunks[0][:80]
    out = [schema(bilan_items)]
    for ch in chunks[1:]:
        title, _, content = ch.partition("\n")
        num, reste = re.match(r"(\d\.\d) (.*)", title.strip()).groups()
        h = md_block(content.strip())
        assert h.count('<p><em>Le cours') == 1, num
        h = h.replace("<p><em>Le cours", '<p class="cours"><em>Le cours', 1)
        h = badges(colgroup(h, "fn", 3))
        court = " court" if h.count("<tr>") <= 4 else ""
        out.append(f'<div class="fonction{court}"><h3><span class="num">{num}</span>'
                   f'{html.escape(reste)}</h3>{h}</div>')
    return "".join(out)


def bilan(s):
    h = badges(colgroup(md_block(s), "bilan", 3))
    assert h.count("<p><strong>Ce que le diagnostic interne nous apprend") == 1
    return h.replace("<p><strong>Ce que le diagnostic", '<p class="lecon"><strong>Ce que le diagnostic', 1)


def coupe_dernier_mot(t):
    """Coupe au dernier espace hors balise, pour garder le dernier mot (balises comprises) avec la pastille."""
    depth, last, i = 0, -1, 0
    while i < len(t):
        if t[i] == "<":
            j = t.index(">", i)
            depth += -1 if t[i + 1] == "/" else (0 if t[j - 1] == "/" else 1)
            i = j + 1
            continue
        if t[i].isspace() and depth == 0:
            last = i
        i += 1
    return t[:last], t[last + 1:]


def synthese(s):
    cards, cur = [], None
    for line in s.splitlines():
        line = line.strip()
        if not line:
            continue
        mt = re.fullmatch(r"\*\*(.+?)\*\*", line)
        if mt:
            cur = {"title": mt.group(1), "items": []}
            cards.append(cur)
            continue
        mi = re.match(r"\d+\.\s+(.*?)\s+—\s+\*(fort|moyen|faible)\*$", line)
        if mi and cur is not None:
            cur["items"].append((inline_md(mi.group(1)), mi.group(2)))
            continue
        raise ValueError(f"Ligne de synthèse non reconnue : {line}")
    out = []
    for c in cards:
        kind = "f" if c["title"].startswith("Forces") else "fa"
        lis = ""
        for t, w in c["items"]:
            debut, dernier = coupe_dernier_mot(t)
            lis += f'<li>{debut} <span class="nw">{dernier} <span class="wt wt-{w}">{w}</span></span></li>'
        out.append(f'<div class="card {kind}"><h4>{html.escape(c["title"])}</h4><ol>{lis}</ol></div>')
    return '<div class="synth">' + "".join(out) + "</div>"


order = [
    ("1. Le cadre", "cadre", cadre),
    ("2. Les sept fonctions", "fonctions", fonctions),
    (TITRE_BILAN, "bilan", bilan),
    ("4. Synthèse pour le SWOT", "synthese", synthese),
    ("5. À compléter par l'équipe", "completer", md_block),
    ("À retenir", "retenir", md_block),
    ("Sources", "sources", md_block),
]
assert {t for t, _, _ in order} == set(sections), (set(sections) ^ {t for t, _, _ in order})

blocks = [f'<section class="{key}"><h2>{html.escape(title)}</h2>{fn(sections[title])}</section>'
          for title, key, fn in order]
doc_body = typo("\n".join(blocks)).replace("ᵉ", "<sup>e</sup>")

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
        "septembre", "octobre", "novembre", "décembre"]
an, mois, jour = front["date"].split("-")
date_fr = f"{int(jour)} {MOIS[int(mois) - 1]} {an}"
serie, numero, intitule = re.match(r"(.*?) — (\d+)\. (.*)", front["titre"]).groups()
TITRE = "Diagnostic interne — ESSAI Research Studio"

CSS = """
@page { size: A4; }
:root { --navy:#1f3a5f; --ink:#1d2330; --muted:#5b6475; --line:#d9dee7; --soft:#f3f5f9; }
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
h3 { font-size: 12pt; margin: 5.5mm 0 1.5mm; display: flex; align-items: center; gap: 2.5mm;
     font-weight: 700; break-after: avoid; }
h3 .num { display: inline-flex; height: 6.8mm; min-width: 9.5mm; padding: 0 1.6mm; border-radius: 1.4mm;
          background: var(--navy); color: #fff; align-items: center; justify-content: center;
          font-weight: 800; font-size: 10.5pt; }
p { margin: 1.5mm 0; }
p.cours { font-size: 9.3pt; color: var(--muted); font-style: italic; margin: 0 0 2.2mm;
          break-after: avoid; break-inside: avoid; }
p.tabtitle { margin: 4mm 0 1.5mm; break-after: avoid; }
ul, ol { padding-left: 5.5mm; margin: 1.5mm 0; }
li { margin: 1.1mm 0; }
strong { font-weight: 700; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 9.8pt; line-height: 1.36; }
table.fn col.c1 { width: 45%; } table.fn col.c2 { width: 42%; } table.fn col.c3 { width: 13%; }
table.corr col.c1 { width: 35%; } table.corr col.c2 { width: 65%; }
table.bilan { break-inside: avoid; }
table.bilan col.c1 { width: 26%; } table.bilan col.c2 { width: 11%; } table.bilan col.c3 { width: 63%; }
thead { display: table-header-group; }
th { background: var(--navy); color: #fff; text-align: left; font-weight: 700; padding: 1.5mm 2.2mm; font-size: 9pt; }
td { padding: 1.8mm 2.2mm; vertical-align: top; border-bottom: .6pt solid var(--line); }
tr { break-inside: avoid; }
tbody tr:nth-child(even) td { background: #f8f9fb; }
td.om { text-align: center; vertical-align: middle; }
td em { color: var(--muted); }
.badge { display: inline-block; padding: .8mm 2.2mm; border-radius: 10pt; font-weight: 700; font-size: 8.6pt; white-space: nowrap; }
.b-of  { background: #d4eedd; color: #14532d; }
.b-om  { background: #e9f6ee; color: #1e6b3d; }
.b-mix { background: #fff0d1; color: #7a4b00; }
.b-mf  { background: #f8d6d2; color: #8f1d17; }
.b-mm  { background: #fcebe9; color: #9c2f28; }
.b-low { background: #eef0f3; color: #5b6475; }
figure.schema { margin: 1mm 0 2mm; break-inside: avoid; }
figure.schema svg { width: 92%; height: auto; display: block; margin: 0 auto; }
figure.schema figcaption { text-align: center; font-size: 9pt; color: var(--muted); margin-top: 1.5mm; }
p.lecon { background: #eaf1fb; border-left: 3pt solid var(--navy); border-radius: 0 2mm 2mm 0;
          padding: 3mm 4mm; margin: 4mm 0 0; break-inside: avoid; }
.synth { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; break-inside: avoid; }
.card { border: .8pt solid var(--line); border-radius: 2mm; padding: 3mm 3.5mm 2mm; }
.card.f { border-top: 3pt solid #1e7a46; }
.card.fa { border-top: 3pt solid #b4372f; }
.card h4 { margin: 0 0 1.5mm; font-size: 11.5pt; }
.card.f h4 { color: #1e6b3d; } .card.fa h4 { color: #9c2f28; }
.card ol { font-size: 10pt; line-height: 1.4; }
.wt { display: inline-block; font-size: 7.6pt; font-weight: 700; padding: .2mm 1.6mm; border-radius: 8pt;
      margin-left: .8mm; vertical-align: 1px; }
.nw { white-space: nowrap; }
.wt-fort { background: var(--navy); color: #fff; }
.wt-moyen { background: #e3e7ee; color: var(--ink); }
.wt-faible { background: #f1f2f4; color: var(--muted); }
section.completer ul { background: var(--soft); border-radius: 2mm; padding: 2.5mm 4mm 2.5mm 9mm; break-inside: avoid; }
section.retenir { break-inside: avoid; }
section.retenir ul { background: #eaf1fb; border-left: 3pt solid var(--navy); border-radius: 0 2mm 2mm 0;
                     padding: 3mm 4mm 3mm 9mm; }
section.sources ul { font-size: 8.8pt; line-height: 1.35; }
sup { font-size: .7em; line-height: 0; }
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
  <div class="meta">Équipe : {html.escape(front["equipe"])} · {date_fr}</div>
  <div class="status">{typo(html.escape(front["statut"]))}</div>
</header>
{doc_body}
</body></html>"""
open(out_html, "w", encoding="utf-8").write(page)

FOOTER = """<div style="width:100%; padding:0 16mm; font-family:'Fira Sans','DejaVu Sans',sans-serif; font-size:7.5pt;
color:#7a8294; display:flex; justify-content:space-between;">
<span>ESSAI Learning · Diagnostic interne · ESSAI Research Studio</span>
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
