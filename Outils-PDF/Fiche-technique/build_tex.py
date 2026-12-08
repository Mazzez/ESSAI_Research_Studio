"""Construit la version LaTeX (noir et blanc) de la fiche technique à partir du .md.

Le .md est la référence. Le script convertit son texte avec pandoc, remplace l'image
par le schéma TikZ (recopié dans le .tex, qui reste autonome), met « À retenir » dans
un encadré et écrit à la main le bloc de titre. Les annexes commencent chacune sur
une nouvelle page.
Usage : python3 build_tex.py
"""
import re
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent   # Outils-PDF/Fiche-technique/
RACINE = ICI.parent.parent               # racine du dépôt
MD = RACINE / "md" / "ESSAI-Learning_Fiche-technique-Research-Studio.md"
TEX = RACINE / "LaTeX" / "ESSAI-Learning_Fiche-technique-Research-Studio_LaTeX.tex"

md = MD.read_text(encoding="utf-8")
_, entete, _ = md.split("---", 2)
front = dict(re.findall(r'^(\w+): "?(.*?)"?\s*$', entete, flags=re.M))
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]
a, m, j = front["date"].split("-")
DATE = f"{int(j)} {MOIS[int(m) - 1]} {a}"


def tranche(debut, fin=None):
    i = md.index(debut)
    return md[i:md.index(fin, i)] if fin else md[i:]


def pandoc(texte):
    r = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "latex", "--wrap=preserve",
         "--shift-heading-level-by=-1"],
        input=texte, capture_output=True, text=True, check=True)
    return r.stdout


corps = pandoc(tranche("## En bref", "## Sources"))
sources = pandoc(tranche("## Sources"))

# L'image devient le schéma TikZ, recopié dans le .tex
LEGENDE = "Research Studio sur le serveur de l'ESSAI (le prompt sort, les documents restent)"


def figure(mt):
    tikz = (ICI / "figures" / f"{mt.group(1)}.tikz").read_text(encoding="utf-8").strip()
    return ("\\begin{figure}[!htbp]\n\\centering\n\\begin{adjustbox}{max width=\\linewidth}\n" + tikz +
            "\n\\end{adjustbox}\n\\caption{" + LEGENDE + "}\\label{fig:architecture}\n\\end{figure}")


corps, n = re.subn(r"\\begin\{figure\}.*?\{figures/(fiche_\w+)\.png\}.*?\\end\{figure\}",
                   figure, corps, flags=re.S)
assert n == 1, f"{n} figure trouvée au lieu de 1"

# « À retenir » dans un encadré, comme les énoncés du document 07
corps, n = re.subn(r"\\hypertarget\{[^}]*\}\{%\n\\section\{À retenir\}\\label\{[^}]*\}\}\s*"
                   r"(\\begin\{itemize\}.*?\\end\{itemize\})",
                   lambda mt: "\\begin{enonce}{À retenir}\n" + mt.group(1) + "\n\\end{enonce}",
                   corps, flags=re.S)
assert n == 1, "encadré « À retenir » introuvable"

# Chaque annexe commence sur une nouvelle page
corps, n = re.subn(r"(\\hypertarget\{annexe-a\d[^}]*\}\{%\n\\section)", r"\\clearpage\n\1", corps)
assert n == 4, f"{n} annexes trouvées au lieu de 4"


# Tableaux : petit corps, en-têtes en gras
def entetes_gras(mt):
    tete = mt.group(2)
    if "\\begin{minipage}" in tete:
        tete = re.sub(r"(\\raggedright\n)(.+?)(\n\\end\{minipage\})", r"\1\\textbf{\2}\3", tete)
    else:
        cellules = tete.rstrip().removesuffix("\\\\").split(" & ")
        tete = " & ".join(f"\\textbf{{{c.strip()}}}" for c in cellules) + " \\\\\n"
    return mt.group(1) + tete + mt.group(3)


corps = re.sub(r"(\\toprule\\noalign\{\}\n)(.*?)(\\midrule\\noalign\{\}\n\\endhead)", entetes_gras, corps,
               flags=re.S)
# Dans les annexes, un tableau ne se coupe pas entre deux pages, et un titre suivi
# d'un tableau reste avec lui : le tableau est mis dans une boîte, puis LaTeX vérifie,
# avant le titre, qu'il reste assez de place pour le titre et la boîte entière.
TABLEAU = re.compile(r"\\begin\{longtable\}\[\]\{(.*?)\}\n\\toprule\\noalign\{\}\n(.*?)"
                     r"\\midrule\\noalign\{\}\n\\endhead\n\\bottomrule\\noalign\{\}\n\\endlastfoot\n(.*?)"
                     r"\\end\{longtable\}", re.S)


def en_boite(mt):
    colonnes, tete, lignes = mt.groups()
    return ("\\sbox{\\boitetableau}{\\small\\begin{tabular}{" + colonnes + "}\n\\toprule\n" + tete
            + "\\midrule\n" + lignes + "\\bottomrule\n\\end{tabular}}\n")


POSE = "\\par\\vspace{\\LTpre}\\noindent\\usebox{\\boitetableau}\\par\\vspace{\\LTpost}\n"


def annexes(texte):
    def titre_et_tableau(mt):
        return (en_boite(TABLEAU.match(mt.group(2)))
                + "\\needspace{\\dimexpr\\ht\\boitetableau+\\dp\\boitetableau+\\LTpre+3\\baselineskip\\relax}\n"
                + mt.group(1) + POSE)
    texte, n1 = re.subn(r"(\\hypertarget\{[^}]*\}\{%\n\\subsection\{[^\n]*\n\n)(\\begin\{longtable\}.*?\\end\{longtable\})",
                        titre_et_tableau, texte, flags=re.S)
    texte, n2 = TABLEAU.subn(lambda mt: en_boite(mt) + POSE, texte)
    assert "\\begin{longtable}" not in texte, "un tableau des annexes n'a pas été converti"
    print(f"annexes : {n1} tableaux sous un titre, {n2} autres")
    return texte


i = corps.index("\\clearpage")
corps = corps[:i] + annexes(corps[i:])
corps = corps.replace("\\begin{longtable}", "\\begingroup\\small\n\\begin{longtable}")
corps = corps.replace("\\end{longtable}", "\\end{longtable}\n\\endgroup")


# Espaces insécables : milliers, nombre et unité, n°, $
def insecables(t):
    for _ in range(2):
        t = re.sub(r"(\d) (\d{3})\b", r"\1~\2", t)
    t = re.sub(r"(\d) (Go|To|DT|VA|W|s|\\%|\\\$)(?![\w])", r"\1~\2", t)
    t = re.sub(r"\b([Vv]ersion) (\d)", r"\1~\2", t)
    return t.replace("n° ", "n°~")


corps, sources = insecables(corps), insecables(sources)

PREAMBULE = r"""% Compiler avec XeLaTeX (deux passes).
% Fiche technique de ESSAI Research Studio, avec ses quatre annexes techniques.
% Version noir et blanc, tirée du .md du même nom (""" + DATE + r""").
\documentclass[11pt,a4paper]{article}

\usepackage{fontspec}
\usepackage[french]{babel}
\frenchsetup{og=«,fg=»,SmallCapsFigTabCaptions=false,StandardItemLabels=true}
\babelhyphenation{ESSAI}
\usepackage[a4paper,top=2.0cm,bottom=2.1cm,left=2.0cm,right=2.0cm,headheight=14pt,headsep=0.5cm,footskip=0.9cm]{geometry}
\usepackage{microtype}
\usepackage{array,tabularx,booktabs,ragged2e,longtable,calc}
\usepackage{enumitem}
\usepackage{needspace}
\newsavebox{\boitetableau}
\usepackage{graphicx}
\usepackage{adjustbox}
\usepackage{caption}
\captionsetup{font=small,labelfont=bf,labelsep=colon,skip=5pt}
\usepackage{xcolor}
\colorlet{figtrait}{black}
\colorlet{figtitre}{black}
\colorlet{figfond}{black!5}
\usepackage{tcolorbox}
\usepackage{titlesec}
\usepackage{fancyhdr,lastpage}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,calc,fit,backgrounds,babel}
\usepackage{xurl}
\usepackage[hidelinks,unicode]{hyperref}
\urlstyle{same}
\hypersetup{
  pdftitle={Fiche technique · ESSAI Research Studio},
  pdfauthor={Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine},
  pdfsubject={Projet de Management des organisations · ESSAI Learning},
  pdfdisplaydoctitle=true
}

\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.2}
\setcounter{secnumdepth}{0}
\titleformat{\section}{\normalfont\large\bfseries}{}{0pt}{}[{\vspace{1pt}\titlerule[0.5pt]}]
\titlespacing*{\section}{0pt}{9pt}{4pt}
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
\fancyhead[L]{\footnotesize ESSAI Research Studio · Fiche technique}
\fancyhead[R]{\footnotesize """ + front["reference"].replace("version", "· version").replace(", ", " ") + r"""}
\fancyfoot[L]{\footnotesize ESSAI Learning · Management des organisations (2A)}
\fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}

\newtcolorbox{enonce}[1]{
  colback=white,colframe=black,colbacktitle=black,coltitle=white,
  title={#1},fonttitle=\bfseries,boxrule=0.6pt,arc=2pt,
  boxsep=0pt,left=9pt,right=10pt,top=6pt,bottom=6pt,
  toptitle=3pt,bottomtitle=3pt,before skip=8pt,after skip=6pt}

\begin{document}

\thispagestyle{plain}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[L]{\footnotesize ESSAI Learning · Management des organisations (2A)}%
  \fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}}
{\small\scshape ESSAI Learning · Management des organisations (2A)\par}
\vspace{1mm}
{\LARGE\bfseries Fiche technique de ESSAI Research Studio\par}
\vspace{1mm}
{\large Assistant de recherche documentaire de l'ESSAI\par}
\vspace{2mm}
{\small
\textbf{Équipe :} Ben Hamad Bacem · Chouchene Ibtihel · Dhaouadi Ela · Mazzez Mohamed Amine\\
\textbf{Enseignante :} """ + front["encadrement"] + r"""\\
\textbf{Date :} """ + DATE + r""" \quad·\quad \textbf{Référence :} """ + front["reference"] + r"""\par}
\vspace{1mm}
\noindent\rule{\linewidth}{0.8pt}\par
{\small\itshape """ + front["statut"] + r"""\par}

"""

TEX.write_text(PREAMBULE + corps + "\n{\\sloppy\n" + sources + "}\n\n\\end{document}\n", encoding="utf-8")
print("écrit :", TEX.name, len(TEX.read_text(encoding="utf-8")), "caractères")
