"""Construit la version LaTeX (noir et blanc) des documents 03 à 10, avec la mise en page
de la fiche technique : bloc de titre, en-tête et pied de page, titres soulignés, tableaux en
petit corps avec en-têtes en gras, citations encadrées et encadré « À retenir ».

Le .md de chaque document est la référence : le script ne change pas son texte. Il adapte
seulement la typographie (pas de tiret cadratin : « — fort » devient « (fort) ») et la largeur
des colonnes. Il recopie dans le .tex les schémas TikZ du 03, du 04 et du 05, et dessine la
matrice du 06 en quatre cadres. Chaque .tex garde la date d'origine de son document.

Usage : python3 build_tex_docs.py [03 04 ...]   (sans argument : les huit documents)
Le script lit les .md dans md/ et les schémas dans Outils-PDF/figures-latex/, et écrit les .tex dans LaTeX/.
Puis compiler chaque .tex avec XeLaTeX, trois passes (le 03 et le 04 contiennent de l'arabe, géré par babel).
"""
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent          # Outils-PDF/
RACINE = ICI.parent                            # racine du dépôt
MD, FIG, OUT = RACINE / "md", ICI / "figures-latex", RACINE / "LaTeX"

EQUIPE = "Ben Hamad Bacem · Chouchene Ibtihel · Dhaouadi Ela · Mazzez Mohamed Amine"
ENSEIGNANTE = "Mme Lilia Trabelsi Masmoudi"

DOCS = {
    "03": dict(md="ESSAI-Learning_03_PESTEL-Research-Studio.md",
               tex="ESSAI-Learning_03_PESTEL-Research-Studio_LaTeX.tex", court="03. Analyse PESTEL",
               figure=("pestel", "2. Les six facteurs",
                       "Les six facteurs extérieurs qui agissent sur Research Studio")),
    "04": dict(md="ESSAI-Learning_04_Porter-Research-Studio.md",
               tex="ESSAI-Learning_04_Porter-Research-Studio_LaTeX.tex", court="04. Les 5 forces de Porter",
               figure=("porter", "2. Les cinq forces",
                       "Les cinq forces de Porter autour de Research Studio, avec leur intensité")),
    "05": dict(md="ESSAI-Learning_05_Diagnostic-interne-Research-Studio.md",
               tex="ESSAI-Learning_05_Diagnostic-interne-Research-Studio_LaTeX.tex", court="05. Diagnostic interne",
               figure=("diagnostic", "2. Les sept fonctions",
                       "Les sept fonctions de Research Studio et le bilan de chacune (voir la partie 3)")),
    "06": dict(md="ESSAI-Learning_06_SWOT-Research-Studio.md",
               tex="ESSAI-Learning_06_SWOT-Research-Studio_LaTeX.tex", court="06. Matrice SWOT"),
    "07": dict(md="ESSAI-Learning_07_Vision-et-mission-Research-Studio.md",
               tex="ESSAI-Learning_07_Vision-et-mission_LaTeX.tex", court="07. Vision et mission"),
    # Le 08, le 09 et le 10 n'ont pas d'en-tête YAML : leur date et leur étape sont lues dans
    # le bloc qui suit le titre, et le script vérifie qu'elles y figurent bien.
    "08": dict(md="ESSAI-Learning_08_Objectifs-Research-Studio.md",
               tex="ESSAI-Learning_08_Objectifs-Research-Studio_LaTeX.tex", court="08. Objectifs",
               date="28 novembre 2026, mis à jour le 3 décembre 2026",
               statut="Étape 5 de la planification."),
    "09": dict(md="ESSAI-Learning_09_Choix-de-la-strategie.md",
               tex="ESSAI-Learning_09_Choix-de-la-strategie_LaTeX.tex", court="09. Choix de la stratégie",
               date="29 novembre 2026, mis à jour le 3 décembre 2026",
               statut="Étape 6 de la planification. Proposition à discuter en équipe."),
    "10": dict(md="ESSAI-Learning_10_Plans-et-budget-Research-Studio.md",
               tex="ESSAI-Learning_10_Plans-et-budget-Research-Studio_LaTeX.tex", court="10. Plans et budget",
               date="3 décembre 2026", statut="Étape 7 de la planification."),
}

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]

# Largeur relative des colonnes, selon l'en-tête du tableau (premier titre, nombre de colonnes)
LARGEURS = {
    ("Fait", 3): [46, 40, 14],
    ("Force", 3): [24, 14, 62],
    ("Fonction du cours", 2): [34, 66],
    ("Constat", 3): [46, 42, 12],
    ("Fonction", 3): [24, 14, 62],
    ("Les mots de la vision", 3): [25, 45, 30],
    ("Les mots de la mission", 3): [25, 45, 30],
    ("Vérification", 2): [38, 62],
    ("Proposition", 3): [19, 59, 22],
    ("Objectif stratégique", 3): [28, 26, 46],
    ("Objectif opérationnel", 3): [47, 19, 34],
    ("Objectif du document 08", 2): [27, 73],
    ("Question", 2): [14, 86],
    ("Plan", 4): [16, 21, 22, 41],
    ("Choix du 09", 3): [19, 43, 38],
    ("Objectif stratégique", 4): [19, 24, 30, 27],
    ("Rôle", 4): [18, 20, 52, 10],
    ("OP", 5): [23, 13, 17, 39, 8],
    ("Période", 5): [11, 22, 24, 20, 23],
    ("", 3): [18, 41, 41],
    ("Poste", 3): [21, 63, 16],
    ("Signal d'alerte", 3): [36, 15, 49],
    ("Année", 3): [9, 79, 12],
    ("Type de PFE", 3): [24, 64, 12],
    ("Étape", 2): [72, 28],
    ("Point soumis à l'équipe", 3): [68, 16, 16],
}


def date_fr(iso):
    a, m, j = iso.split("-")
    return f"{int(j)} {MOIS[int(m) - 1]} {a}"


def lire(num, conf):
    """Rend (titre, sous-titre, date, statut, corps en Markdown) du document."""
    texte = (MD / conf["md"]).read_text(encoding="utf-8")
    if texte.startswith("---"):
        _, entete, corps = texte.split("---", 2)
        front = dict(re.findall(r'^(\w+): "?(.*?)"?\s*$', entete, flags=re.M))
        titre = front["titre"].split(" — ", 1)[1]
        corps = re.sub(r"^\s*# .*\n", "", corps, count=1)
        return titre, None, date_fr(front["date"]), front["statut"], corps
    # 08, 09 et 10 : titre, puis un bloc d'en-tête jusqu'à la première ligne vide
    lignes = texte.split("\n")
    assert lignes[0].startswith("# "), conf["md"]
    titre = f"{num}. {lignes[0][2:].strip()}"
    i = 1
    while not lignes[i].strip():
        i += 1
    debut = i
    while lignes[i].strip():
        i += 1
    bloc = "\n".join(lignes[debut:i])
    assert conf["date"] in bloc and f"Document {num}" in bloc, f"bloc d'en-tête inattendu : {conf['md']}"
    return titre, "ESSAI Research Studio", conf["date"], conf["statut"], "\n".join(lignes[i:])


def typographie_md(corps):
    """Adaptations de forme, avant pandoc : pas de tiret cadratin hors des titres de sources."""
    corps = re.sub(r"^(#+ [A-Z]) — ", r"\1 · ", corps, flags=re.M)                 # ### P — Politique
    corps = re.sub(r"\*(Sources|Repères) — ", r"*\1 : ", corps)                     # *Sources — …*
    corps = re.sub(r" — (\*(?:fort|moyen|faible)\*(?: · \d\d(?:, \d\d)*)?)[ \t]*$", r" (\1)", corps,
                   flags=re.M)                                                      # … — *fort* · 03
    return corps


def grille_vote(corps):
    """09 : les points soumis au vote (Accord / À revoir) deviennent une petite grille à cocher."""
    motif = r"\*\*([^*\n]+)\*\*\n\n- \[ \] Accord\n- \[ \] À revoir\n\n"
    points = re.findall(motif, corps)
    if not points:
        return corps
    grille = ("| Point soumis à l’équipe | Accord | À revoir |\n|---|---|---|\n"
              + "".join(f"| {p} | $\\square$ | $\\square$ |\n" for p in points) + "\n")
    debut = re.search(motif, corps).start()
    corps = re.sub(motif, "", corps)
    return corps[:debut] + grille + corps[debut:]


def largeurs_md(corps):
    """Récrit la ligne de séparation de chaque tableau connu pour fixer la largeur des colonnes."""
    lignes = corps.split("\n")
    for i in range(len(lignes) - 1):
        if lignes[i].startswith("|") and re.match(r"^\|\s*:?-{3,}", lignes[i + 1]):
            cellules = [c.strip().replace("’", "'").strip("*").split("**")[0].strip()
                        for c in lignes[i].strip().strip("|").split("|")]
            cle = (cellules[0], len(cellules))
            if cle in LARGEURS:
                lignes[i + 1] = "|" + "|".join("-" * w for w in LARGEURS[cle]) + "|"
            else:
                print("   (largeurs par défaut :", cle, ")")
    return "\n".join(lignes)


def pandoc(texte):
    r = subprocess.run(["pandoc", "-f", "markdown+autolink_bare_uris+lists_without_preceding_blankline", "-t", "latex", "--wrap=preserve",
                        "--shift-heading-level-by=-1", "--columns=10"],
                       input=texte, capture_output=True, text=True, check=True)
    return r.stdout


def matrice_swot(md_section):
    """Matrice du 06 : quatre cadres, avec les codes F, Fa, O et M devant chaque point."""
    codes = {"Forces": "F", "Faiblesses": "Fa", "Opportunités": "O", "Menaces": "M"}
    cadres = []
    for nom, code in codes.items():
        m = re.search(rf"^### {nom}\n\n\*(.+?)\*\n\n(.*?)(?=\n### |\Z)", md_section, flags=re.S | re.M)
        assert m, nom
        sous_titre, liste = m.group(1), m.group(2).strip()
        tex = pandoc(liste)
        tex = re.sub(r"\\begin\{enumerate\}\n\\def\\labelenumi\{\\arabic\{enumi\}\.\}\n(\\tightlist\n)?",
                     rf"\\begin{{enumerate}}[label=\\textbf{{{code}\\arabic*}}, leftmargin=2.3em, labelsep=0.45em, "
                     rf"itemsep=1.5pt, topsep=2pt]" + "\n", tex)
        cadres.append(f"\\begin{{tcolorbox}}[swot, title={{{nom}}}]\n"
                      f"{{\\footnotesize\\itshape {pandoc(sous_titre).strip()}\\par}}\n{tex.strip()}\n\\end{{tcolorbox}}")
    return ("\\begin{tcbraster}[raster columns=2, raster equal height=rows, raster column skip=3mm, "
            "raster row skip=3mm, raster before skip=4pt, raster after skip=6pt]\n" + "\n".join(cadres)
            + "\n\\end{tcbraster}\n")


def entetes_gras(mt):
    tete = mt.group(2)
    if "\\begin{minipage}" in tete:
        tete = re.sub(r"(\\raggedright\n)(.+?)(\n\\end\{minipage\})", r"\1\\textbf{\2}\3", tete)
    return mt.group(1) + tete + mt.group(3)


def insecables(t):
    """Espaces insécables : milliers, nombre et unité, n°, version."""
    for _ in range(2):
        t = re.sub(r"(\d) (\d{3})\b", r"\1~\2", t)
    t = re.sub(r"(\d) (Go|To|DT|VA|W|h|s|\\%|\\\$)(?![\w])", r"\1~\2", t)
    t = re.sub(r"\b([Vv]ersion) (\d)", r"\1~\2", t)
    return t.replace("n° ", "n°~")


SIGNES = {"→": r"\ensuremath{\rightarrow}", "≈": r"\ensuremath{\approx}", "÷": r"\ensuremath{\div}",
          "−": r"\ensuremath{-}", "ᵉ": r"\textsuperscript{e}"}


def construire(num):
    conf = DOCS[num]
    titre, sous_titre, date, statut, corps = lire(num, conf)
    corps = largeurs_md(grille_vote(typographie_md(corps)))

    matrice = None
    if num == "06":  # la matrice est dessinée à part, le reste passe par pandoc
        m = re.search(r"(## 3\. La matrice SWOT\n)(.*?)(?=\n## )", corps, flags=re.S)
        matrice = matrice_swot(m.group(2))
        corps = corps[:m.start(2)] + "\nMATRICESWOT\n" + corps[m.end(2):]

    tex = pandoc(corps)

    if matrice:
        tex = tex.replace("MATRICESWOT", matrice)

    if "figure" in conf:  # schéma TikZ du document d'origine, juste après le titre de sa partie
        nom, section, legende = conf["figure"]
        tikz = (FIG / f"{nom}.tikz").read_text(encoding="utf-8").strip()
        # Le schéma est mesuré avant le titre : titre et schéma restent sur la même page.
        boite = ("\\sbox{\\boitefigure}{\\begin{adjustbox}{max width=\\linewidth}\n" + tikz + "\n\\end{adjustbox}}\n"
                 "\\needspace{\\dimexpr\\ht\\boitefigure+\\dp\\boitefigure+7\\baselineskip\\relax}\n")
        fig = "\\begin{figure}[H]\n\\centering\n\\usebox{\\boitefigure}\n\\caption{" + legende + "}\n\\end{figure}\n"
        tex, n = re.subn(r"(\\hypertarget\{[^}]*\}\{%\n\\section\{" + re.escape(section) + r"\}\\label\{[^}]*\}\}\n)",
                         lambda m: boite + m.group(1) + "\n" + fig, tex)
        assert n == 1, f"{num} : partie « {section} » introuvable"

    # « À retenir » dans l'encadré de la fiche
    tex, n = re.subn(r"\\hypertarget\{[^}]*\}\{%\n\\section\{À retenir\}\\label\{[^}]*\}\}\s*"
                     r"(\\begin\{itemize\}.*?\\end\{itemize\})",
                     lambda m: "\\begin{enonce}{À retenir}\n" + m.group(1) + "\n\\end{enonce}", tex, flags=re.S)
    print(f"   À retenir : {n}")

    # Citations (vision, mission, cibles) dans un cadre léger
    tex = tex.replace("\\begin{quote}", "\\begin{cadre}").replace("\\end{quote}", "\\end{cadre}")

    # Une annexe commence sur une nouvelle page
    tex = re.sub(r"(\\hypertarget\{annexe[^}]*\}\{%\n\\section)", r"\\clearpage\n\1", tex)

    # Un titre ne reste pas seul en bas de page
    tex = re.sub(r"(\\hypertarget\{[^}]*\}\{%\n\\subsection[^\n]*\n\n)((?:[^\n\\][^\n]*\n\n|\\emph[^\n]*\n\n)?)(\\begin\{longtable\})",
                 lambda m: f"\\needspace{{{15 if m.group(2) else 14}\\baselineskip}}\n" + m.group(1) + m.group(2) + m.group(3),
                 tex)  # titre (et sa phrase d'introduction) suivi d'un tableau
    tex = re.sub(r"(?<!baselineskip\}\n)(\\hypertarget\{[^}]*\}\{%\n\\subsection)", r"\\needspace{6\\baselineskip}\n\1", tex)
    tex = re.sub(r"(\\hypertarget\{[^}]*\}\{%\n\\section)", r"\\needspace{9\\baselineskip}\n\1", tex)

    # Tableaux : en-têtes en gras ; petit corps (très petit au-delà de quatre colonnes)
    tex = re.sub(r"(\\toprule\\noalign\{\}\n)(.*?)(\\midrule\\noalign\{\}\n\\endhead)", entetes_gras, tex, flags=re.S)

    def corps_tableau(m):
        n_col = m.group(0).split("\\toprule", 1)[0].count("\\real{")
        taille = "\\footnotesize" if n_col >= 5 else "\\small"
        return "\\begingroup" + taille + "\n" + m.group(0) + "\n\\endgroup"
    tex = re.sub(r"\\begin\{longtable\}.*?\\end\{longtable\}", corps_tableau, tex, flags=re.S)

    # Sources numérotées : [1], [2]… comme les renvois du texte
    m = re.search(r"(\\needspace\{9\\baselineskip\}\n)?\\hypertarget\{sources\}", tex)
    if m:
        suite = [p for p in (tex.find("\\needspace{9\\baselineskip}", m.end()), tex.find("\\begin{enonce}", m.end()),
                             tex.find("\\hypertarget{", m.end()), tex.find("\\clearpage", m.end())) if p >= 0]
        fin = min(suite) if suite else len(tex)
        bloc = tex[m.start():fin].replace("\\def\\labelenumi{\\arabic{enumi}.}", "\\def\\labelenumi{[\\arabic{enumi}]}")
        tex = tex[:m.start()] + "{\\sloppy\n" + bloc + "}\n" + tex[fin:]
    # Annexe : tableaux un peu plus petits, pour qu'elle tienne sur sa page
    m = re.search(r"\\hypertarget\{annexe", tex)
    if m:
        tex = tex[:m.start()] + tex[m.start():].replace("\\begingroup\\small\n\\begin{longtable}",
                                                        "\\begingroup\\footnotesize\n\\begin{longtable}")
    # \Needspace* mesure exactement la place restante (\needspace seul coupait trop tôt)
    tex = tex.replace("\\needspace{", "\\Needspace*{")

    # Arabe (ELM, « علم ») et quelques signes absents de la police
    tex = re.sub(r"([\u0600-\u06FF]+)", r"\\foreignlanguage{arabic}{\1}", tex)
    for signe, code in SIGNES.items():
        tex = tex.replace(signe, code)
    tex = insecables(tex)
    assert "—" not in re.sub(r"\\section\{Sources\}.*", "", tex, flags=re.S), f"{num} : tiret cadratin restant"

    preambule = PREAMBULE.replace("@COURT@", conf["court"]).replace("@NUM@", num)
    titre_bloc = (TITRE.replace("@TITRE@", titre).replace("@DATE@", date).replace("@NUM@", num)
                  .replace("@STATUT@", statut)
                  .replace("@SOUSTITRE@", f"\\vspace{{1mm}}\n{{\\large {sous_titre}\\par}}\n" if sous_titre else ""))
    entete = f"% Compiler avec XeLaTeX (trois passes).\n% Document {num} : {titre}.\n% Version noir et blanc, tirée du .md du même nom, avec la mise en page de la fiche technique.\n"
    (OUT / conf["tex"]).write_text(entete + preambule + titre_bloc + tex + "\n\\end{document}\n", encoding="utf-8")
    print(f"{num} → {conf['tex']}")


PREAMBULE = r"""\documentclass[11pt,a4paper]{article}

\usepackage{fontspec}
\usepackage[bidi=default, french]{babel}
\babelprovide[import]{arabic}
\babelfont[arabic]{rm}{DejaVu Sans}
\frenchsetup{og=«,fg=»,SmallCapsFigTabCaptions=false,StandardItemLabels=true}
\babelhyphenation{ESSAI}
\usepackage[a4paper,top=2.0cm,bottom=2.1cm,left=2.0cm,right=2.0cm,headheight=14pt,headsep=0.5cm,footskip=0.9cm]{geometry}
\usepackage{microtype}
\usepackage{array,tabularx,booktabs,ragged2e,longtable,calc}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage{graphicx}
\usepackage{adjustbox}
\usepackage{amssymb}
\usepackage{caption}
\usepackage{float}
\newsavebox{\boitefigure}
\captionsetup{font=small,labelfont=bf,labelsep=colon,skip=5pt}
\usepackage{xcolor}
\usepackage{tcolorbox}
\tcbuselibrary{raster}
\usepackage{titlesec}
\usepackage{fancyhdr,lastpage}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,calc,fit,backgrounds}
\usepackage{xurl}
\usepackage[hidelinks,unicode]{hyperref}
\urlstyle{same}
\hypersetup{
  pdftitle={@COURT@ · ESSAI Research Studio},
  pdfauthor={Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine},
  pdfsubject={Projet de Management des organisations · ESSAI Learning},
  pdfdisplaydoctitle=true
}

\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\LTpre}{8pt}
\setlength{\LTpost}{8pt}
\setlength{\emergencystretch}{1.5em}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.2}
\setcounter{secnumdepth}{0}
\titleformat{\section}{\normalfont\large\bfseries}{}{0pt}{}[{\vspace{1pt}\titlerule[0.5pt]}]
\titlespacing*{\section}{0pt}{11pt}{4pt}
\titleformat{\subsection}{\normalfont\normalsize\bfseries}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{8pt}{3pt}
\setlist{itemsep=2pt,parsep=0pt,topsep=3pt,partopsep=0pt}
\setlist[itemize]{label=\textbullet}
\providecommand{\tightlist}{\setlength{\itemsep}{1pt}\setlength{\parskip}{0pt}}
\raggedbottom
\setlength{\textfloatsep}{10pt plus 2pt minus 2pt}
\setlength{\floatsep}{8pt plus 2pt minus 2pt}
\setlength{\intextsep}{8pt plus 2pt minus 2pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
\fancyhead[L]{\footnotesize ESSAI Research Studio · @COURT@}
\fancyhead[R]{\footnotesize Document @NUM@}
\fancyfoot[L]{\footnotesize ESSAI Learning · Management des organisations (2A)}
\fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}

\newtcolorbox{enonce}[1]{
  colback=white,colframe=black,colbacktitle=black,coltitle=white,
  title={#1},fonttitle=\bfseries,boxrule=0.6pt,arc=2pt,
  boxsep=0pt,left=9pt,right=10pt,top=6pt,bottom=6pt,
  toptitle=3pt,bottomtitle=3pt,before skip=8pt,after skip=6pt}
\newtcolorbox{cadre}{
  colback=black!4,colframe=black,boxrule=0pt,leftrule=2.5pt,arc=0pt,outer arc=0pt,
  boxsep=0pt,left=9pt,right=9pt,top=5pt,bottom=5pt,before skip=6pt,after skip=6pt}
\tcbset{swot/.style={colback=white,colframe=black,colbacktitle=black,coltitle=white,
  fonttitle=\bfseries,fontupper=\small,boxrule=0.6pt,arc=2pt,boxsep=0pt,
  left=6pt,right=6pt,top=4pt,bottom=5pt,toptitle=2.5pt,bottomtitle=2.5pt}}

\begin{document}

"""

TITRE = r"""\thispagestyle{plain}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[L]{\footnotesize ESSAI Learning · Management des organisations (2A)}%
  \fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}}
{\small\scshape ESSAI Learning · Management des organisations (2A) · Parcours 1\par}
\vspace{1mm}
{\LARGE\bfseries @TITRE@\par}
@SOUSTITRE@\vspace{2mm}
{\small
\textbf{Équipe :} """ + EQUIPE + r"""\\
\textbf{Enseignante :} """ + ENSEIGNANTE + r"""\\
\textbf{Date :} @DATE@ \quad·\quad \textbf{Document :} @NUM@\par}
\vspace{1mm}
\noindent\rule{\linewidth}{0.8pt}\par
{\small\itshape @STATUT@\par}

"""

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for num in (sys.argv[1:] or DOCS):
        construire(num)
