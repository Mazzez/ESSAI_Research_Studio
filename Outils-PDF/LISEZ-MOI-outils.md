# Outils PDF · ESSAI Learning

Ces scripts refont les PDF du projet avec la même mise en page. Testés le 4 décembre 2026 : lancés sur les .md actuels, ils redonnent exactement les PDF du dossier `4_PDF-actuels` (0 pixel de différence).

## Ce qu'il faut

- Python 3 avec `markdown`, `beautifulsoup4` (document 10), `playwright` et son navigateur Chromium, `pillow` (vérification).
- La police Fira Sans installée.
- Google Chrome (commande `google-chrome`) pour le PDF couleur du 10.
- Poppler (`pdftoppm`, `pdftotext`, `pdfinfo`) pour les vérifications.
- TeX Live avec le français (babel-french), LuaLaTeX et l'arabe, pour les versions LaTeX.
- Si le navigateur de Playwright est dans `/opt/pw-browsers`, lancer les scripts avec `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`.

## Les commandes

Lancer les commandes depuis n'importe quel dossier ; garder tous les scripts ensemble dans ce dossier.

| Document | Commandes |
|---|---|
| 03 · PESTEL | `python3 build_pdf_pestel.py 03.md 03.html 03.pdf` (le schéma `pestel_schema.svg` est déjà fait ; le refaire avec `make_schema.py` seulement si on change le schéma) |
| 04 · Porter | `python3 build_pdf_porter.py 04.md 04.html 04.pdf` (le schéma `porter_schema.svg` est déjà fait, avec `make_schema_porter.py`). Ce script reprend le style de `build_pdf_pestel.py` : les deux fichiers doivent rester dans le même dossier |
| 05 · Diagnostic interne | `python3 build_pdf_diag.py 05.md 05.html 05.pdf` |
| 06 · SWOT (fiche d'une page) | `python3 build_fiche_swot.py 06.md 06.html 06.pdf` |
| 07 · Vision et mission | `python3 build_doc07.py 07.md 07.html 07.pdf` |
| 10 · Plans et budget, couleur | `python3 build_pdf_doc10.py 10.md 10.pdf` |
| 10 · Plans et budget, LaTeX | `python3 md_to_tex_doc10.py 10.md 10_LaTeX.tex`, puis `pdflatex` trois fois de suite |

Versions LaTeX : le 04 et le 05 se compilent avec LuaLaTeX ; le 07, le 08, le 09 et le 10 avec pdfLaTeX (deux ou trois fois de suite, pour les numéros de page). Pour le 08 et le 09, il n'y a pas de script : on modifie directement le .tex.

## La méthode de vérification

1. **Avant de changer le texte**, refaire le PDF avec l'ancien .md et le comparer au PDF actuel : `python3 pixdiff.py ancien.pdf refait.pdf` doit afficher `total : 0`. Si ce n'est pas le cas, corriger le script d'abord.
2. **Après le changement**, comparer le texte du PDF et celui du .md : `python3 wdiff.py document.pdf document.md "texte du pied de page"`. Les seuls écarts doivent venir de la mise en page (pastilles, en-têtes de tableau, ordre des colonnes).
3. Regarder les pages qui ont changé, et vérifier que les termes écartés par les règles du projet n'apparaissent pas.
