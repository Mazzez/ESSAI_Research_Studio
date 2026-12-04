"""Convertit le document 10 (.md) en LaTeX noir et blanc, dans le style des documents 08 et 09.

Usage : python3 md_to_tex.py <entree.md> <sortie.tex>
Le .md reste la référence : le .tex est régénéré à chaque changement.
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
lines = open(src, encoding="utf-8").read().split("\n")

PREAMBULE = r"""% !TeX program = pdflatex
% !TeX encoding = UTF-8
% ESSAI Learning, document 10 (version noir et blanc). Source autonome en UTF-8.
% Compiler deux ou trois fois avec pdfLaTeX (ou LuaLaTeX) pour mettre à jour la pagination.
\documentclass[11pt,a4paper]{article}

\usepackage{iftex}
\ifPDFTeX
  \usepackage[T1]{fontenc}
  \usepackage[utf8]{inputenc}
  \usepackage{lmodern}
\else
  \usepackage{fontspec}
  \setmainfont{Latin Modern Roman}
\fi
\usepackage[french]{babel}
\frenchsetup{og=«,fg=»}
\babelhyphenation{ESSAI}
\usepackage[a4paper,top=2cm,bottom=2.3cm,left=2.2cm,right=2.2cm,footskip=1cm]{geometry}
\usepackage{microtype}
\usepackage{array,tabularx,xltabular,booktabs,ragged2e}
\usepackage{enumitem}
\usepackage{needspace}
\usepackage{titlesec}
\usepackage{fancyhdr,lastpage}
\usepackage{xurl}
\usepackage[unicode,hidelinks]{hyperref}
\hypersetup{
  pdftitle={Plans et budget — ESSAI Research Studio},
  pdfauthor={Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela et Mazzez Mohamed Amine},
  pdfsubject={Management des organisations — ESSAI Learning, document 10},
  pdflang={fr},pdfdisplaydoctitle=true
}

% Mise en page de la série ESSAI Learning (noir et blanc).
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\setlength{\tabcolsep}{4.5pt}
\setlength{\emergencystretch}{1em}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{2pt}
\renewcommand{\arraystretch}{1.23}
\titlespacing*{\section}{0pt}{13pt}{5pt}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}
\raggedbottom
\urlstyle{same}
\setlist{leftmargin=*,itemsep=2pt,parsep=0pt,topsep=3pt}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\footnotesize ESSAI Learning · Plans et budget · ESSAI Research Studio}
\fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}

% Colonnes des tableaux : texte aligné à gauche (L, Y) ou à droite (R).
\newcolumntype{L}[1]{>{\RaggedRight\arraybackslash}p{#1}}
\newcolumntype{R}[1]{>{\RaggedLeft\arraybackslash}p{#1}}
\newcolumntype{Y}{>{\RaggedRight\arraybackslash}X}
% Lignes « Sources », « Repères » et notes en petit italique.
\newcommand{\reperes}[1]{\par{\footnotesize\itshape #1\par}}

\begin{document}

{\small\scshape ESSAI Learning · Document 10\par}
\vspace{1mm}
{\LARGE\bfseries Plans et budget\par}
\vspace{1mm}
{\large \textbf{ESSAI Research Studio}\par}
{\normalsize Management des organisations (2A) · Parcours 1 · Étape 7 de la planification\par}
\vspace{1.5mm}
{\small
\textbf{Équipe} · Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela et Mazzez Mohamed Amine\\
\textbf{Enseignante} · Mme Lilia Trabelsi Masmoudi\\
\textbf{Date} · 3 décembre 2026\par}
\noindent\rule{\linewidth}{0.8pt}\par
"""

# Colonnes de chaque tableau, d'après ses deux premiers en-têtes : (spécification, longue ?, taille)
TABLES = {
    ("Question", "Réponse"): (r"L{.13\linewidth}Y", False, r"\small"),
    ("Plan", "Horizon"): (r"L{.14\linewidth}L{.19\linewidth}L{.22\linewidth}Y", False, r"\small"),
    ("Choix du 09", "Ce que le plan prévoit"): (r"L{.2\linewidth}YY", False, r"\small"),
    ("Objectif stratégique", "Cible de juin 2028"): (r"L{.17\linewidth}L{.22\linewidth}L{.26\linewidth}Y", False, r"\small"),
    ("Rôle", "Fonction (05)"): (r"L{.16\linewidth}L{.2\linewidth}YL{.09\linewidth}", False, r"\small"),
    ("OP", "Quand"): (r"L{.19\linewidth}L{.12\linewidth}L{.15\linewidth}YL{.1\linewidth}", True, r"\small"),
    ("Période", "OS1 · Réunir et relier"): (r"L{.1\linewidth}L{.2\linewidth}L{.25\linewidth}L{.19\linewidth}Y", True, r"\footnotesize"),
    ("", "A · PC complet avec carte 16 Go (recommandée)"): (r"L{.15\linewidth}YY", False, r"\small"),
    ("Poste", "Détail"): (r"L{.2\linewidth}YR{.13\linewidth}", False, r"\small"),
    ("Signal d’alerte", "Contrôle"): (r"L{.3\linewidth}L{.15\linewidth}Y", False, r"\small"),
    ("Année", "Modules utiles à la plupart des PFE"): (r"L{.08\linewidth}YR{.09\linewidth}", False, r"\small"),
    ("Type de PFE", "Modules utiles selon le sujet"): (r"L{.24\linewidth}YR{.09\linewidth}", False, r"\small"),
    ("Étape", "Temps estimé"): (r"YR{.16\linewidth}", False, r"\small"),
}

ESC = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
       "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def texte(t):
    t = "".join(ESC.get(c, c) for c in t)
    t = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\\emph{\1}", t)
    t = t.replace("≈ ", r"$\approx$~").replace("≈", r"$\approx$")
    t = t.replace("÷", r"$\div$").replace("→", r"$\rightarrow$")
    avant = None
    while avant != t:  # 6 517 -> 6\,517
        avant = t
        t = re.sub(r"(\d) (\d{3})\b", r"\1\\,\2", t)
    t = re.sub(r"(\d) (DT|Go|To|VA|W|h|\\%|\\\$)(?![A-Za-zÀ-ÿ])", r"\1~\2", t)
    t = re.sub(r"\b(\d+)(er|re|e)(?=[\s,–])", r"\1\\textsuperscript{\2}", t)
    return t


def inl(t):
    parts = re.split(r"(https?://\S+)", t)
    return "".join(r"\url{" + p + "}" if i % 2 else texte(p) for i, p in enumerate(parts))


def place_avant_titre(j):
    """Place à réserver avant un titre : plus grande si un long tableau suit."""
    if lines[j].strip() == "### Le temps nécessaire":  # garder cette partie de l'annexe sur une seule page
        return r"\Needspace{22\baselineskip}"
    k = j + 1
    while k < len(lines) and not lines[k].strip():
        k += 1
    if k < len(lines) and lines[k].startswith("|"):
        cle = tuple(re.sub(r"\*\*", "", h).strip() for h in cellules(lines[k])[:2])
        if TABLES.get(cle, ("", False))[1]:
            return r"\Needspace{12\baselineskip}"
    return r"\Needspace{6\baselineskip}"


def cellules(ligne):
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def tableau(bloc):
    tete = cellules(bloc[0])
    corps = [cellules(l) for l in bloc[2:]]
    cle = tuple(re.sub(r"\*\*", "", h).strip() for h in tete[:2])
    if cle not in TABLES:
        raise SystemExit(f"Tableau non reconnu : {cle}")
    spec, longue, taille = TABLES[cle]
    entete = " & ".join(r"\textbf{" + inl(h) + "}" if h else "" for h in tete) + r" \\"
    rangs = [" & ".join(inl(c) for c in r) + r" \\" for r in corps]
    sortie = ["\\begingroup" + taille]
    if longue:
        sortie += [r"\begin{xltabular}{\linewidth}{@{}" + spec + "@{}}",
                   r"\toprule", entete, r"\midrule", r"\endfirsthead",
                   r"\toprule", entete, r"\midrule", r"\endhead",
                   r"\bottomrule", r"\endlastfoot"]
        sortie += ("\n\\midrule[0.3pt]\n").join(rangs).split("\n")
        sortie += [r"\end{xltabular}", r"\endgroup"]
    else:
        sortie += [r"\noindent\begin{tabularx}{\linewidth}{@{}" + spec + "@{}}",
                   r"\toprule", entete, r"\midrule"]
        sortie += ("\n\\midrule[0.3pt]\n").join(rangs).split("\n")
        sortie += [r"\bottomrule", r"\end{tabularx}\par", r"\endgroup"]
    return sortie


corps = []
i = 0
# Le titre et l'en-tête (lignes jusqu'à la première section) sont dans le préambule.
while not lines[i].startswith("## "):
    i += 1
num_section = 0
while i < len(lines):
    l = lines[i]
    if not l.strip():
        i += 1
        continue
    if l.startswith("## "):
        titre = l[3:].strip()
        m = re.match(r"(\d+)\. (.*)", titre)
        if m:
            num_section += 1
            assert int(m.group(1)) == num_section, titre
            corps += ["", place_avant_titre(i), r"\section{" + inl(m.group(2)) + "}"]
        else:
            if titre == "Sources" or titre.startswith("Annexe"):
                corps += ["", r"\clearpage"]
            corps += ["", place_avant_titre(i), r"\section*{" + inl(titre) + "}"]
        i += 1
        continue
    if l.startswith("### "):
        titre = l[4:].strip()
        m = re.match(r"(\d+)\.(\d+) (.*)", titre)
        if m:
            assert int(m.group(1)) == num_section, titre
            corps += ["", place_avant_titre(i), r"\subsection{" + inl(m.group(3)) + "}"]
        else:
            corps += ["", place_avant_titre(i), r"\subsection*{" + inl(titre) + "}"]
        i += 1
        continue
    if l.startswith("|"):
        bloc = []
        while i < len(lines) and lines[i].startswith("|"):
            bloc.append(lines[i])
            i += 1
        corps += [""] + tableau(bloc)
        continue
    if re.match(r"- ", l):
        items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(lines[i][2:])
            i += 1
        corps += ["", r"\begin{itemize}"] + [r"  \item " + inl(t) for t in items] + [r"\end{itemize}"]
        continue
    if re.match(r"\d+\. ", l):
        items = []
        while i < len(lines) and re.match(r"\d+\. ", lines[i]):
            items.append(re.sub(r"^\d+\. ", "", lines[i]))
            i += 1
        corps += ["", r"\begin{enumerate}"] + [r"  \item " + inl(t) for t in items] + [r"\end{enumerate}"]
        continue
    m = re.fullmatch(r"\*([^*].*[^*])\*", l.strip())
    if m:
        corps += ["", r"\reperes{" + inl(m.group(1)) + "}"]
        i += 1
        continue
    corps += ["", inl(l.strip())]
    i += 1

with open(out, "w", encoding="utf-8") as f:
    f.write(PREAMBULE + "\n".join(corps).lstrip("\n").join(["\n", "\n"]) + "\n\\end{document}\n")
print("ok :", out)
