# Outils PDF · ESSAI Learning

Ces scripts refont les PDF et les versions LaTeX du projet avec la même mise en page. Testés le 4 décembre 2026 : lancés sur les .md actuels, ils redonnent exactement les PDF du dossier `4_PDF-actuels` (0 pixel de différence). Testés de nouveau le 8 décembre 2026 depuis ce dépôt : les trois scripts LaTeX redonnent exactement les .tex du dossier `LaTeX/`, et le script couleur de la fiche technique redonne exactement son PDF (0 pixel de différence).

## Ce qu'il faut

- Python 3 avec `markdown`, `beautifulsoup4` (document 10), `playwright` et son navigateur Chromium, `pillow` (vérification).
- La police Fira Sans installée.
- Google Chrome (commande `google-chrome`) pour le PDF couleur du 10.
- Poppler (`pdftoppm`, `pdftotext`, `pdfinfo`) pour les vérifications.
- pandoc, et TeX Live avec XeLaTeX, le français (babel-french) et l'arabe, pour les versions LaTeX ; les polices Latin Modern et DejaVu Sans (pour le mot arabe « علم » du 03 et du 04).
- Si le navigateur de Playwright est dans `/opt/pw-browsers`, lancer les scripts avec `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`.

## Les commandes

Lancer les commandes depuis n'importe quel dossier ; garder tous les scripts ensemble dans ce dossier. Les scripts LaTeX trouvent eux-mêmes les .md dans `md/` et écrivent les .tex dans `LaTeX/`.

| Document | Commandes |
|---|---|
| 03 · PESTEL | `python3 build_pdf_pestel.py 03.md 03.html 03.pdf` (le schéma `pestel_schema.svg` est déjà fait ; le refaire avec `make_schema.py` seulement si on change le schéma) |
| 04 · Porter | `python3 build_pdf_porter.py 04.md 04.html 04.pdf` (le schéma `porter_schema.svg` est déjà fait, avec `make_schema_porter.py`). Ce script reprend le style de `build_pdf_pestel.py` : les deux fichiers doivent rester dans le même dossier |
| 05 · Diagnostic interne | `python3 build_pdf_diag.py 05.md 05.html 05.pdf` |
| 06 · SWOT (fiche d'une page) | `python3 build_fiche_swot.py 06.md 06.html 06.pdf` |
| 07 · Vision et mission | `python3 build_doc07.py 07.md 07.html 07.pdf` |
| 10 · Plans et budget, couleur | `python3 build_pdf_doc10.py 10.md 10.pdf` |
| 03 à 10 · versions LaTeX | `python3 build_tex_docs.py` refait les huit .tex ; `python3 build_tex_docs.py 07 10` n'en refait que deux. Les schémas du 03, du 04 et du 05 sont dans `figures-latex/` |
| Cahier des charges fonctionnel · LaTeX | `python3 Cahier-des-charges/build_tex.py` ; ses quatre schémas TikZ sont dans `Cahier-des-charges/figures/` |
| Fiche technique · LaTeX | `python3 Fiche-technique/build_tex.py` ; son schéma TikZ est dans `Fiche-technique/figures/` |
| Fiche technique · couleur | `python3 Fiche-technique/build_pdf_couleur.py fiche.md fiche.html fiche.pdf`, avec le .md du dossier `md/` : le script lit le schéma dans `md/figures/` |

Versions LaTeX : depuis le 8 décembre 2026, elles ont toutes la mise en page de la fiche technique. Chaque .tex se compile avec XeLaTeX, trois fois de suite (pour « page x / y »). Les scripts ne changent pas le texte des .md : ils adaptent seulement la typographie et la largeur des colonnes, et recopient les schémas TikZ. Les figures des .md du cahier des charges et de la fiche (`md/figures/`) se refont en couleur depuis leur dossier `figures/` : `xelatex "\def\figname{nom}\input{standalone.tex}"` (`standalone_couleur.tex` pour la fiche), puis `pdftoppm -png -r 220 -singlefile` (et `pdftocairo -svg` pour la fiche).

## La méthode de vérification

1. **Avant de changer le texte**, refaire le PDF avec l'ancien .md et le comparer au PDF actuel : `python3 pixdiff.py ancien.pdf refait.pdf` doit afficher `total : 0`. Si ce n'est pas le cas, corriger le script d'abord.
2. **Pour une version LaTeX**, relancer son script sur l'ancien .md : le .tex obtenu doit être identique à l'ancien (`cmp ancien.tex nouveau.tex` n'affiche rien).
3. **Après le changement**, comparer le texte du PDF et celui du .md : `python3 wdiff.py document.pdf document.md "texte du pied de page"`. Les seuls écarts doivent venir de la mise en page (pastilles, en-têtes de tableau, ordre des colonnes).
4. Regarder les pages qui ont changé, et vérifier que les termes écartés par les règles du projet n'apparaissent pas.
