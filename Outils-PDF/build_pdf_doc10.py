"""Convertit le document 10 (.md) en HTML stylé, puis en PDF avec Chrome headless."""
import re
import subprocess
import sys
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString

src = Path(sys.argv[1])
out_pdf = Path(sys.argv[2])
html_path = out_pdf.with_suffix(".html")

md_text = src.read_text(encoding="utf-8")
body = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
soup = BeautifulSoup(body, "html.parser")

# 1. Classes des tableaux, d'après leurs en-têtes
signatures = {
    ("Question", "Réponse"): "t-bref",
    ("Plan", "Horizon"): "t-plan",
    ("Choix du 09", "Ce que le plan prévoit"): "t-strat",
    ("Objectif stratégique", "Cible de juin 2028"): "t-os",
    ("Rôle", "Fonction (05)"): "t-roles",
    ("OP", "Quand"): "t-op",
    ("Période", "OS1 · Réunir et relier"): "t-cal",
    ("", "A · PC complet avec carte 16 Go (proposée par l’équipe)"): "t-options",
    ("Poste", "Détail"): "t-budget",
    ("Poste", "Hypothèse"): "t-budget",
    ("Poste", "Période"): "t-total",
    ("Signal d’alerte", "Contrôle"): "t-ctrl",
    ("Choix revu", "Effet sur les plans et le budget"): "t-09",
    ("Année", "Modules utiles à la plupart des PFE"): "t-annexe-a",
    ("Type de PFE", "Modules utiles selon le sujet"): "t-annexe-b",
    ("Étape", "Temps estimé"): "t-temps",
}
for table in soup.find_all("table"):
    heads = tuple(th.get_text(" ", strip=True) for th in table.find_all("th"))[:2]
    cls = signatures.get(heads)
    if cls is None:
        raise SystemExit(f"Tableau non reconnu : {heads}")
    table["class"] = [cls]

# 2. Bloc d'en-tête (première ligne après le titre) et lignes de sources
for h in soup.find_all("h2"):
    if h.get_text(strip=True) == "Sources":
        h["class"] = h.get("class", []) + ["sources"]
    if h.get_text(strip=True).startswith("Annexe"):
        h["class"] = h.get("class", []) + ["annexe"]
h1 = soup.find("h1")
h1.find_next_sibling("p")["class"] = ["meta"]
for p in soup.find_all("p"):
    first = p.contents[0] if p.contents else None
    if getattr(first, "name", None) == "em" and re.match(r"(Sources|Repères|Les prix)", first.get_text()):
        p["class"] = ["src"]

# 3. Typographie française et liens cliquables, seulement dans le texte
NB = " "
url_re = re.compile(r"(https?://\S+)")
def typo(s: str) -> str:
    s = re.sub(r"(?<=\d) (?=\d{3}\b)", NB, s)                      # 6 517
    s = re.sub(r"(?<=\d) (?=(DT|%|Go|To|W|VA|kWh|h|ans?|mois|pages)\b)", NB, s)
    s = re.sub(r" (?=[:;!?»])", NB, s)                             # avant : ; ! ? »
    s = s.replace("« ", "«" + NB)
    s = re.sub(r"(?<=[≈÷]) ", NB, s)
    s = re.sub(r"\b(chapitre|partie|Porter,|document|documents|parcours) (?=\d)", lambda m: m.group(1) + NB, s)
    return s

for node in list(soup.find_all(string=True)):
    if not isinstance(node, NavigableString) or node.parent.name in ("style", "script", "a"):
        continue
    text = str(node)
    if url_re.search(text):
        parts = url_re.split(text)
        new_nodes = []
        for i, part in enumerate(parts):
            if i % 2 == 1:
                a = soup.new_tag("a", href=part)
                a.string = part
                a["class"] = ["url"]
                new_nodes.append(a)
            elif part:
                new_nodes.append(NavigableString(typo(part)))
        for n in new_nodes:
            node.insert_before(n)
        node.extract()
    else:
        node.replace_with(NavigableString(typo(text)))

css = r"""
@page {
  size: A4;
  margin: 13mm 13mm 15mm 13mm;
  @bottom-left { content: "ESSAI Research Studio · Document 10 · Plans et budget"; font: 7pt "Fira Sans", sans-serif; color: #6b7785; }
  @bottom-right { content: counter(page) " / " counter(pages); font: 7pt "Fira Sans", sans-serif; color: #6b7785; }
}
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "Fira Sans", "DejaVu Sans", sans-serif; font-size: 9.6pt; line-height: 1.34; color: #1b1f24; margin: 0; }
h1 { font-size: 21pt; color: #12355b; margin: 0 0 4pt; letter-spacing: -0.2pt; }
p.meta { font-size: 8.6pt; color: #3d4752; border-left: 3pt solid #12355b; padding: 2pt 0 2pt 8pt; margin: 0 0 10pt; line-height: 1.45; }
h2 { font-size: 13.2pt; color: #12355b; border-bottom: 1.1pt solid #12355b; padding-bottom: 2pt; margin: 13pt 0 5pt; break-after: avoid; }
h3 { font-size: 10.8pt; color: #1f4e79; margin: 10pt 0 4pt; break-after: avoid; }
p { margin: 4pt 0 6pt; }
p.src { font-size: 7.9pt; color: #56606b; margin-top: 2pt; }
ul, ol { margin: 3pt 0 6pt; padding-left: 16pt; }
li { margin: 1.5pt 0; }
strong { color: #10263f; font-weight: 700; }
table { border-collapse: collapse; width: 100%; font-size: 8pt; line-height: 1.3; margin: 5pt 0 8pt; table-layout: fixed; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: #e6edf5; color: #12355b; text-align: left; font-weight: 600; }
th, td { border: 0.55pt solid #b9c5d2; padding: 2.6pt 4pt; vertical-align: top; overflow-wrap: anywhere; }
td:empty { background: #fafbfc; }
a.url { color: #1f4e79; text-decoration: none; overflow-wrap: anywhere; word-break: break-all; font-size: 7.5pt; }
/* largeurs de colonnes */
table.t-bref td:first-child, table.t-bref th:first-child { width: 13%; }
table.t-bref { font-size: 8.8pt; background: #f4f7fb; }
table.t-plan th:nth-child(1) { width: 13%; } table.t-plan th:nth-child(2) { width: 19%; } table.t-plan th:nth-child(3) { width: 22%; }
table.t-strat th:nth-child(1) { width: 20%; }
table.t-os th:nth-child(1) { width: 18%; } table.t-os th:nth-child(2) { width: 24%; } table.t-os th:nth-child(3) { width: 29%; }
table.t-roles th:nth-child(1) { width: 17%; } table.t-roles th:nth-child(2) { width: 21%; } table.t-roles th:nth-child(4) { width: 8%; }
table.t-op th:nth-child(1) { width: 19%; } table.t-op th:nth-child(2) { width: 12%; } table.t-op th:nth-child(3) { width: 15%; } table.t-op th:nth-child(5) { width: 9%; }
table.t-cal { font-size: 7.8pt; }
table.t-cal th:nth-child(1) { width: 11%; } table.t-cal th:nth-child(2) { width: 20%; } table.t-cal th:nth-child(3) { width: 25%; } table.t-cal th:nth-child(4) { width: 19%; } table.t-cal th:nth-child(5) { width: 25%; }
table.t-options th:nth-child(1) { width: 14%; }
table.t-budget th:nth-child(1) { width: 22%; } table.t-budget th:nth-child(3) { width: 19%; }
table.t-budget td:nth-child(3) { text-align: right; }
table.t-total th:nth-child(1) { width: 26%; } table.t-total th:nth-child(2) { width: 24%; } table.t-total th:nth-child(3) { width: 14%; }
table.t-total td:nth-child(3) { text-align: right; }
table.t-ctrl th:nth-child(1) { width: 30%; } table.t-ctrl th:nth-child(2) { width: 14%; }
table.t-09 th:nth-child(1) { width: 28%; }
h2 + table, h3 + table { break-before: avoid; }
h2.sources { break-before: page; }
h2.annexe { break-before: page; }
table.t-annexe-a th:nth-child(1) { width: 9%; } table.t-annexe-a th:nth-child(3) { width: 10%; }
table.t-annexe-b th:nth-child(1) { width: 24%; } table.t-annexe-b th:nth-child(3) { width: 10%; }
table.t-annexe-a td:nth-child(3), table.t-annexe-b td:nth-child(3) { text-align: right; }
table.t-temps th:nth-child(2) { width: 18%; } table.t-temps td:nth-child(2) { text-align: right; }
table:not(.t-op):not(.t-cal) { break-inside: avoid; }
"""

html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>ESSAI Learning — 10. Plans et budget de ESSAI Research Studio</title>
<style>{css}</style></head>
<body>{soup}</body></html>"""
html_path.write_text(html, encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
    "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", html_path.resolve().as_uri(),
], check=True, capture_output=True)
print("PDF :", out_pdf, out_pdf.stat().st_size, "octets")
