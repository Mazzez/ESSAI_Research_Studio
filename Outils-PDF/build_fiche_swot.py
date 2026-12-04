"""Construit la fiche SWOT d'une page (A4 paysage) à partir du document 06 (.md).

Usage : python3 build_fiche_swot.py <entree.md> <sortie.html> <sortie.pdf>
Même mise en page que la fiche du 22 novembre 2026 ; le contenu vient tel quel du .md.
Les numéros des documents d'origine (03, 04, 05) restent dans le .md mais ne sont pas
affichés sur la fiche.
"""
import html
import re
import sys

from playwright.sync_api import sync_playwright

src_md, out_html, out_pdf = sys.argv[1], sys.argv[2], sys.argv[3]
text = open(src_md, encoding="utf-8").read()
body = re.match(r"^---\n.*?\n---\n(.*)$", text, re.S).group(1)

sections = {}
for p in re.split(r"^## ", body, flags=re.M)[1:]:
    title, _, content = p.partition("\n")
    sections[title.strip()] = content.strip()


def sub(content):
    out = {}
    for p in re.split(r"^### ", content, flags=re.M)[1:]:
        title, _, c = p.partition("\n")
        out[title.strip()] = c.strip()
    return out


NBSP = " "


def typo(s):
    parts = re.split(r"(<[^>]+>)", s)
    for i, t in enumerate(parts):
        if t.startswith("<"):
            continue
        t = t.replace("« ", "«" + NBSP).replace(" »", NBSP + "»")
        t = re.sub(r" ([:;?!])", NBSP + r"\1", t)
        t = re.sub(r"(\d) (%|DT|Go)", r"\1" + NBSP + r"\2", t)
        parts[i] = t
    return "".join(parts)


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def coupe_dernier_mot(t):
    """Dernier espace hors balise : le dernier mot reste avec les étiquettes."""
    depth, last, i = 0, -1, 0
    while i < len(t):
        if t[i] == "<":
            j = t.index(">", i)
            depth += -1 if t[i + 1] == "/" else 1
            i = j + 1
            continue
        if t[i].isspace() and depth == 0:
            last = i
        i += 1
    return t[:last], t[last + 1:]


# --- Le projet en bref ----------------------------------------------------------
bref = sub(sections["2. Le projet en bref"])
constat_lines = [l for l in bref["Le constat"].splitlines() if l.strip()]
assert constat_lines[0] == "*hypothèse à vérifier*"
constat = inline(" ".join(constat_lines[1:]))
solution = inline(" ".join(l for l in bref["La solution"].splitlines() if l.strip()))
cm = bref["Comment ça marche"]
cm_intro = inline(" ".join(l for l in cm.splitlines() if l.strip() and not re.match(r"\d+\. ", l)))
couches = [inline(re.sub(r"^\d+\. ", "", l)) for l in cm.splitlines() if re.match(r"\d+\. ", l)]
assert len(couches) == 3

# --- La matrice -----------------------------------------------------------------
QUADS = [("Forces", "f", "+"), ("Faiblesses", "w", "−"), ("Opportunités", "o", "↗"), ("Menaces", "m", "!")]
mat = sub(sections["3. La matrice SWOT"])
quads_html = []
compte = {}
for nom, cls, icone in QUADS:
    lines = [l.strip() for l in mat[nom].splitlines() if l.strip()]
    desc = re.fullmatch(r"\*(.+?)\*", lines[0]).group(1).split(" · ")[0]
    items = []
    for l in lines[1:]:
        m = re.fullmatch(r"\d+\.\s+(.*?)\s+—\s+\*(fort|moyen|faible)\*(?:\s+·\s+([\d, ]+))?", l)
        assert m, l
        txt, poids, _src = m.groups()
        debut, dernier = coupe_dernier_mot(inline(txt))
        tags = f'<span class="poids {poids}">{poids}</span>'
        items.append(f'<li>{debut} <span class="nw">{dernier} {tags}</span></li>')
    compte[nom] = len(items)
    quads_html.append(
        f'<section class="q {cls}"><div class="qh"><span class="ico">{icone}</span><h3>{nom}</h3>'
        f'<span class="desc">{html.escape(desc)}</span></div><ul>{"".join(items)}</ul></section>')

CSS = """
@page { size: A4 landscape; margin: 0; }
:root { --navy:#1f3a5f; --ink:#1d2330; --muted:#5b6475; --teal:#1f6f8b; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { width: 297mm; height: 210mm; padding: 8mm 10mm 6mm; display: flex; flex-direction: column;
       font-family: 'Fira Sans', 'DejaVu Sans', sans-serif; color: var(--ink);
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
header { display: flex; justify-content: space-between; align-items: flex-end;
         border-bottom: 1.6pt solid var(--navy); padding-bottom: 2mm; }
h1 { margin: 0; font-size: 21pt; line-height: 1.05; color: var(--navy); font-weight: 800; }
.soustitre { font-size: 10.5pt; margin-top: 1mm; }
.equipe { font-size: 8pt; color: var(--muted); margin-top: .8mm; }
.droite { text-align: right; font-size: 8.2pt; line-height: 1.35; }
.droite .gris { color: var(--muted); }
.badge { display: inline-block; margin-top: 1.2mm; background: var(--navy); color: #fff; font-weight: 700;
         font-size: 9pt; padding: 1mm 3.2mm; border-radius: 10pt; }
.cartes { display: grid; grid-template-columns: 0.85fr 1fr 1.5fr; gap: 3mm; margin-top: 2.6mm; }
.carte { background: #f6f8fb; border: .6pt solid #dfe5ee; border-top: 2pt solid var(--teal);
         border-radius: 0 0 2mm 2mm; padding: 1.6mm 3mm 2mm; font-size: 8.3pt; line-height: 1.32; }
.carte h4 { margin: 0 0 .8mm; font-size: 7.4pt; letter-spacing: .06em; text-transform: uppercase; color: var(--teal); }
.carte h4 span { text-transform: none; letter-spacing: 0; font-weight: 400; color: var(--muted); }
.carte p { margin: 0; }
.couches { list-style: none; padding: 0; margin: .9mm 0 0; }
.couches li { display: flex; align-items: center; gap: 1.6mm; margin: .55mm 0; }
.couches .n { display: inline-flex; width: 3.9mm; height: 3.9mm; border-radius: 50%; background: var(--teal);
              color: #fff; font-weight: 700; font-size: 6.8pt; align-items: center; justify-content: center; flex: none; }
.swothead { display: flex; align-items: baseline; gap: 3mm; margin: 2.6mm 0 1.6mm; }
.swothead h2 { margin: 0; font-size: 10pt; letter-spacing: .08em; color: var(--navy); font-weight: 800; }
.swothead span { font-size: 7.8pt; color: var(--muted); }
.swot { flex: 1; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: auto auto; gap: 2.6mm;
        align-content: stretch; }
.q { border-radius: 2.4mm; padding: 1.8mm 3.2mm 1.6mm; border: .7pt solid; }
.q.f { background: #eef7f1; border-color: #cfe6d7; --c: #1f7a45; }
.q.w { background: #fdf4e8; border-color: #f2dcbc; --c: #b35c00; }
.q.o { background: #eef4fb; border-color: #cfdff1; --c: #1f5fa8; }
.q.m { background: #fcefef; border-color: #f1d0d0; --c: #b42318; }
.qh { display: flex; align-items: center; gap: 2mm; margin-bottom: .9mm; }
.qh .ico { display: inline-flex; width: 4.8mm; height: 4.8mm; border-radius: 50%; background: var(--c); color: #fff;
           font-weight: 800; font-size: 9pt; align-items: center; justify-content: center; flex: none; }
.qh h3 { margin: 0; font-size: 11.5pt; color: var(--c); font-weight: 800; }
.qh .desc { margin-left: auto; font-size: 7.4pt; color: var(--muted); }
.q ul { list-style: none; margin: 0; padding: 0; font-size: 8.6pt; line-height: 1.27; }
.q li { position: relative; padding-left: 3.2mm; margin: .55mm 0; }
.q li::before { content: ""; position: absolute; left: .4mm; top: 1.45mm; width: 1.5mm; height: 1.5mm;
                border-radius: 50%; background: var(--c); }
.q strong { color: var(--c); font-weight: 700; }
.nw { white-space: nowrap; }
.poids { display: inline-block; font-size: 6.4pt; font-weight: 700; padding: 0 1.3mm; border-radius: 6pt;
         margin-left: .9mm; vertical-align: 1px; line-height: 1.5; }
.poids.fort { background: var(--c); color: #fff; }
.poids.moyen { border: .6pt solid var(--c); color: var(--c); }
footer { display: flex; justify-content: space-between; gap: 6mm; font-size: 7pt; color: var(--muted);
         margin-top: 1.8mm; }
"""

cartes = f"""
<div class="cartes">
  <div class="carte"><h4>Le constat <span>· hypothèse à vérifier</span></h4><p>{constat}</p></div>
  <div class="carte"><h4>La solution</h4><p>{solution}</p></div>
  <div class="carte"><h4>Comment ça marche</h4><p>{cm_intro}</p>
    <ul class="couches">{"".join(f'<li><span class="n">{i}</span>{c}</li>' for i, c in enumerate(couches, 1))}</ul></div>
</div>"""

page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>ESSAI Research Studio — Analyse SWOT</title>
<style>{CSS}</style></head><body>
<header>
  <div>
    <h1>ESSAI Research Studio</h1>
    <div class="soustitre">Un moteur de recherche académique assisté par IA, pour les étudiants et les enseignants</div>
    <div class="equipe">Équipe : Ben Hamad Bacem · Chouchene Ibtihel · Dhaouadi Ela · Mazzez Mohamed Amine</div>
  </div>
  <div class="droite">
    <div><strong>Management des organisations</strong> · 2<sup>e</sup> année · Novembre 2026</div>
    <div class="gris">Parcours 1 — L'ESSAI comme terrain de projet</div>
    <div class="badge">Sujet : ESSAI Learning</div>
  </div>
</header>
{cartes}
<div class="swothead"><h2>ANALYSE SWOT</h2><span>Forces et faiblesses : le diagnostic interne · Opportunités et menaces : le PESTEL et les 5 forces de Porter</span></div>
<div class="swot">{"".join(quads_html)}</div>
<footer><span>Synthèse du PESTEL, des 5 forces de Porter et du diagnostic interne · À confirmer par le terrain : questionnaire auprès des élèves, entretiens (enseignants, bibliothèque, service informatique).</span><span style="white-space:nowrap">ESSAI · Université de Carthage</span></footer>
</body></html>"""
tete, corps = page.split("<body>", 1)
page = tete + "<body>" + typo(corps)
open(out_html, "w", encoding="utf-8").write(page)

with sync_playwright() as p:
    browser = p.chromium.launch()
    pg = browser.new_page(viewport={"width": 1123, "height": 794})
    pg.set_content(page, wait_until="load")
    pg.evaluate("document.fonts.ready")
    mesure = pg.evaluate("""() => {
      const b = document.body;
      const qs = [...document.querySelectorAll('.q')].map(q => [q.querySelector('h3').textContent,
                  Math.round(q.getBoundingClientRect().height)]);
      return {corps: b.scrollHeight, fenetre: b.clientHeight, cases: qs,
              bas_swot: Math.round(document.querySelector('.swot').getBoundingClientRect().bottom),
              haut_pied: Math.round(document.querySelector('footer').getBoundingClientRect().top)};
    }""")
    pg.pdf(path=out_pdf, width="297mm", height="210mm", print_background=True,
           margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    browser.close()
print("points :", compte)
print("mesures (px) :", mesure)
