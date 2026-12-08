"""Construit la version LaTeX du cahier des charges à partir du .md.

Le .md est la référence. Le script convertit son texte avec pandoc, remplace les
images par les schémas TikZ, met l'objectif principal dans un encadré et écrit à
la main la page de garde et la fiche du cas d'utilisation. Le .tex produit est
autonome : les schémas y sont recopiés.
"""
import re
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent   # Outils-PDF/Cahier-des-charges/
RACINE = ICI.parent.parent               # racine du dépôt
MD = RACINE / "md" / "ESSAI-Learning_Cahier-des-charges-Research-Studio.md"
TEX = RACINE / "LaTeX" / "ESSAI-Learning_Cahier-des-charges-Research-Studio_LaTeX.tex"

md = MD.read_text(encoding="utf-8")


def tranche(debut, fin):
    a = md.index(debut)
    b = md.index(fin, a)
    return md[a:b]


def pandoc(texte):
    r = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "latex", "--wrap=preserve",
         "--shift-heading-level-by=-1"],
        input=texte, capture_output=True, text=True, check=True)
    return r.stdout


corps = pandoc(tranche("## Comment lire ce document", "### 2. Description d'un cas d'utilisation"))
refs = pandoc(tranche("## Références", "## À retenir"))

# Les images deviennent des schémas TikZ, recopiés dans le .tex
legendes = {
    "cdc_bete_a_cornes": "L'expression du besoin (« bête à cornes »)",
    "cdc_pieuvre": "Research Studio dans son environnement (diagramme « pieuvre »)",
    "cdc_planning": "Calendrier d'ensemble, de décembre 2026 à juin 2028 (barres : activités ; losanges : jalons)",
    "cdc_cas_utilisation": "Diagramme de cas d'utilisation de Research Studio",
}


def figure(m):
    nom = m.group(1)
    tikz = (ICI / "figures" / f"{nom}.tikz").read_text(encoding="utf-8").strip()
    return ("\\begin{figure}[!htbp]\n\\centering\n\\begin{adjustbox}{max width=\\linewidth}\n" + tikz + "\n\\end{adjustbox}" +
            f"\n\\caption{{{legendes[nom]}}}\\label{{fig:{nom}}}\n\\end{{figure}}")


corps, n = re.subn(r"\\begin\{figure\}.*?\{figures/(cdc_\w+)\.png\}.*?\\end\{figure\}",
                   figure, corps, flags=re.S)
assert n == 4, f"{n} figures trouvées au lieu de 4"

# L'objectif principal dans un encadré, comme la vision et la mission du document 07
corps, n = re.subn(r"\\begin\{quote\}\s*(.*?)\s*\\end\{quote\}",
                   lambda m: "\\begin{enonce}{Objectif principal}\n" + m.group(1) + "\n\\end{enonce}",
                   corps, flags=re.S)
assert n == 1, "encadré de l'objectif introuvable"

# Tableaux en petit corps
for nom in ("corps", "refs"):
    t = globals()[nom]
    t = t.replace("\\begin{longtable}", "\\begingroup\\small\n\\begin{longtable}")
    t = t.replace("\\end{longtable}", "\\end{longtable}\n\\endgroup")
    globals()[nom] = t

PREAMBULE = r"""% Compiler avec XeLaTeX (deux passes).
% Cahier des charges fonctionnel de ESSAI Research Studio, établi selon la démarche de la norme NF EN 16271.
% Version noir et blanc, tirée du .md du même nom (7 décembre 2026).
\documentclass[11pt,a4paper]{article}

\usepackage{fontspec}
\usepackage[french]{babel}
\frenchsetup{og=«,fg=»,SmallCapsFigTabCaptions=false,StandardItemLabels=true}
\babelhyphenation{ESSAI}
\usepackage[a4paper,top=2.3cm,bottom=2.3cm,left=2.2cm,right=2.2cm,headheight=14pt,headsep=0.6cm,footskip=1cm]{geometry}
\usepackage{microtype}
\usepackage{array,tabularx,booktabs,ragged2e,longtable,calc,xltabular}
\usepackage{enumitem}
\usepackage{graphicx}
\usepackage{adjustbox}
\usepackage{caption}
\captionsetup{font=small,labelfont=bf,labelsep=colon,skip=6pt}
\usepackage{tcolorbox}
\usepackage{titlesec}
\usepackage{fancyhdr,lastpage}
\usepackage{tikz}
\usetikzlibrary{positioning,arrows.meta,shapes.geometric,calc,babel}
\usepackage{xurl}
\usepackage[hidelinks,unicode]{hyperref}
\hypersetup{
  pdftitle={Cahier des charges fonctionnel · ESSAI Research Studio},
  pdfauthor={Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine},
  pdfsubject={Projet de Management des organisations · ESSAI Learning},
  pdfdisplaydoctitle=true
}

\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.25}
\newcolumntype{L}[1]{>{\RaggedRight\arraybackslash}p{#1}}
\newcolumntype{B}[1]{>{\bfseries\RaggedRight\arraybackslash}p{#1}}
\newcolumntype{Y}{>{\RaggedRight\arraybackslash}X}
\setcounter{secnumdepth}{0}
\setcounter{tocdepth}{2}
\titleformat{\section}{\normalfont\Large\bfseries}{}{0pt}{}[{\vspace{2pt}\titlerule[0.6pt]}]
\titlespacing*{\section}{0pt}{16pt}{8pt}
\titleformat{\subsection}{\normalfont\large\bfseries}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}
\setlist{itemsep=2pt,parsep=0pt,topsep=3pt,partopsep=0pt}
\setlist[itemize]{label=\textbullet}
\providecommand{\tightlist}{\setlength{\itemsep}{1pt}\setlength{\parskip}{0pt}}
\raggedbottom

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
\fancyhead[L]{\footnotesize ESSAI Research Studio · Cahier des charges fonctionnel}
\fancyhead[R]{\footnotesize ESSAI-RS-CdCF · version 1.0}
\fancyfoot[L]{\footnotesize ESSAI Learning · Management des organisations (2A)}
\fancyfoot[R]{\footnotesize \thepage\,/\,\pageref*{LastPage}}

\newtcolorbox{enonce}[1]{
  colback=white,colframe=black,colbacktitle=black,coltitle=white,
  title={#1},fonttitle=\bfseries,boxrule=0.6pt,arc=2pt,
  boxsep=0pt,left=9pt,right=10pt,top=8pt,bottom=8pt,
  toptitle=3.5pt,bottomtitle=3.5pt,before skip=9pt,after skip=9pt}

\begin{document}

% ---------------------------------------------------------------------
% Page de garde : identification du document et suivi des versions
% ---------------------------------------------------------------------
\thispagestyle{empty}
\begin{center}
{\small\scshape ESSAI Learning · Management des organisations (2A)\par}
\vspace{2cm}
\rule{\linewidth}{1.2pt}\par\vspace{12pt}
{\fontsize{26}{31}\selectfont\bfseries Cahier des charges fonctionnel\par}
\vspace{10pt}
{\LARGE ESSAI Research Studio\par}
\vspace{6pt}
{\large Assistant de recherche documentaire de l'ESSAI\par}
\vspace{12pt}\rule{\linewidth}{1.2pt}\par
\vspace{8pt}
{\itshape Établi selon la démarche de la norme NF EN 16271\par}
\end{center}
\vspace{1.3cm}
{\bfseries Identification du document\par}\vspace{3pt}
{\small\hyphenpenalty=10000\exhyphenpenalty=10000
\begin{tabularx}{\linewidth}{@{}B{5.3cm}Y@{}}
\toprule
Référence & ESSAI-RS-CdCF, version 1.0 \\
Date & 7 décembre 2026 \\
Produit & ESSAI Research Studio, assistant de recherche documentaire de l'ESSAI \\
Démarche & Cahier des charges fonctionnel, selon la norme NF EN 16271 (février 2013) \\
Maître d'ouvrage\newline{\normalfont (pour qui le produit est fait)} & ESSAI, propriétaire du matériel et de la solution \\
Maître d'œuvre\newline{\normalfont (qui le réalise)} & Équipe ESSAI Research Studio : Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine \\
Financement du serveur & Pas encore accordé : l'équipe propose l'ASIA (Association de la Statistique et de l'Intelligence Artificielle) ; la direction de l'ESSAI choisira entre l'ASIA et l'Université de Carthage \\
Encadrement & Mme Lilia Trabelsi Masmoudi, Management des organisations (2A) \\
\bottomrule
\end{tabularx}\par}
\vspace{0.9cm}
{\bfseries Suivi des versions\par}\vspace{3pt}
{\small
\begin{tabularx}{\linewidth}{@{}L{1.4cm}L{2.9cm}L{3.7cm}Y@{}}
\toprule
\textbf{Version} & \textbf{Date} & \textbf{Auteur} & \textbf{Objet} \\
\midrule
1.0 & 7 décembre 2026 & Équipe ESSAI Research Studio & Première version, établie après le prototype présenté le 7 décembre 2026 \\
\bottomrule
\end{tabularx}\par}
\vfill
\begin{center}{\small Année universitaire 2026-2027\par}\end{center}
\clearpage

{\setlength{\parskip}{2pt}\tableofcontents}
\clearpage
"""

FICHE_UC = r"""
\subsection{2. Description d'un cas d'utilisation : UC2 · Préparer un prompt}\label{uc2}

\begingroup\small\renewcommand{\arraystretch}{1.1}
\setlength{\LTleft}{0pt}\setlength{\LTright}{0pt}
\begin{xltabular}{\linewidth}{@{}B{3.3cm}Y@{}}
\toprule
\multicolumn{2}{@{}l}{\normalsize\textbf{Fiche du cas d'utilisation UC2 · Préparer un prompt}}\\
\midrule
\endfirsthead
\toprule
\multicolumn{2}{@{}l}{\textbf{UC2 · Préparer un prompt (suite)}}\\
\midrule
\endhead
\bottomrule
\endlastfoot
Acteur principal & Élève (ou enseignant). \\ \midrule[0.3pt]
Objectif & Obtenir une consigne qui donne à l'IA de son choix le contexte de l'ESSAI, et la liste des passages à lire pour vérifier la réponse. \\ \midrule[0.3pt]
Préconditions & L'utilisateur est connecté avec son adresse @essai.ucar.tn et a donné l'accord de stockage (UC1). Le module concerné est autorisé par son enseignant (RM6). \\ \midrule[0.3pt]
Déclencheur & L'utilisateur saisit une question. \\ \midrule[0.3pt]
Scénario nominal &
\begin{minipage}[t]{\linewidth}
\begin{enumerate}[nosep,leftmargin=1.5em,label=\arabic*.]
\item L'utilisateur saisit sa question et, s'il le veut, choisit le module.
\item Le système repère dans le graphe les notions de la question.
\item Le système recherche les passages qui traitent ces notions dans les supports autorisés (UC11).
\item Le système rédige le prompt : le niveau de l'utilisateur, les notions et la méthode du cours, et les passages où lire, selon le type de source (RM3 à RM5).
\item Le système vérifie que le prompt ne contient ni texte de document ni nom de personne (RM2).
\item Le système affiche le prompt, prêt à copier, et la liste des passages : module, chapitre, page ou article.
\item L'utilisateur copie le prompt et le pose à l'IA de son choix, hors de Research Studio.
\item L'utilisateur revient vérifier la réponse dans les passages indiqués (UC3).
\end{enumerate}
\vspace{2pt}
\end{minipage} \\ \midrule[0.3pt]
Scénarios alternatifs &
\begin{minipage}[t]{\linewidth}
\begin{itemize}[nosep,leftmargin=1.2em]
\item \textbf{A1, à l'étape 3 :} aucune source de l'ESSAI ne traite la question. Le système le dit et propose de reformuler ; il n'invente aucune source (RM10).
\item \textbf{A2, à l'étape 4 :} le cours ne peut pas être joint à une IA. Le prompt demande de lire le passage dans Research Studio (RM4).
\item \textbf{A3, à l'étape 6 :} l'utilisateur préfère une réponse en local. Le cas continue avec UC4.
\item \textbf{A4, à l'étape 6 :} l'élève demande un contact. Le système propose le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté (UC6).
\end{itemize}
\vspace{2pt}
\end{minipage} \\ \midrule[0.3pt]
Exceptions &
\begin{minipage}[t]{\linewidth}
\begin{itemize}[nosep,leftmargin=1.2em]
\item \textbf{E1, à l'étape 1 :} la question n'a pas de lien avec les études. Le système rappelle que l'outil est réservé à un usage académique (RM8).
\item \textbf{E2, à l'étape 5 :} le contrôle trouve un texte de document ou un nom de personne. Le système le retire avant d'afficher le prompt (RM2).
\item \textbf{E3, à toute étape :} le serveur ne répond pas. Le système affiche un message, et l'utilisateur réessaie plus tard.
\end{itemize}
\vspace{2pt}
\end{minipage} \\ \midrule[0.3pt]
Postconditions & Le prompt et les passages sont affichés ; aucun document n'a quitté le serveur (RM1). Si l'utilisateur a donné l'accord facultatif, sa question est gardée pour améliorer le modèle (RM7). \\ \midrule[0.3pt]
Fonctions liées & FP1 (préparer la question), FC1 (serveur local), FC4 (rien ne sort dans le prompt). \\
\end{xltabular}
\endgroup
"""

TEX.write_text(PREAMBULE + corps + FICHE_UC + "\n{\\sloppy\n" + refs + "}\n\n\\end{document}\n", encoding="utf-8")
print("écrit :", TEX.name, len(TEX.read_text(encoding="utf-8")), "caractères")
