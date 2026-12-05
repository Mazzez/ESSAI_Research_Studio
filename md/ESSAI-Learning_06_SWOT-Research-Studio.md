---
titre: "ESSAI Learning — 06. Matrice SWOT de ESSAI Research Studio"
projet: "Management des organisations (2A) — Parcours 1 : ESSAI Learning"
equipe: "Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine"
date: 2026-11-22
statut: "Étape 3 de la méthode du cours (SWOT). Suite : la vision et la mission."
---

# ESSAI Learning — 06. Matrice SWOT de ESSAI Research Studio

## 1. Le cadre

- **Le but (cours, chapitre 3) :** résumer les deux diagnostics dans une seule matrice. Les **forces** et les **faiblesses** viennent de l'intérieur (diagnostic interne, 05). Les **opportunités** et les **menaces** viennent de l'extérieur (PESTEL, 03, et 5 forces de Porter, 04).
- **D'où viennent les points :** de la synthèse de chacun des trois documents, sans rien ajouter. Quand le PESTEL et Porter disent la même chose, les deux points sont réunis en un seul, avec le poids le plus fort (voir la partie 4). Quatre points du PESTEL ne sont pas repris, par choix de l'équipe : le droit d'auteur et les données personnelles (menace 3, poids fort), l'énergie consommée par l'IA (menace 5, poids moyen), le recul de la lecture (opportunité 5, poids moyen) et le solaire dans les bâtiments publics (opportunité 6, poids moyen).
- **Comment lire :** chaque point garde son poids (**fort** ou **moyen**). Les opportunités et les menaces indiquent aussi leur document d'origine (03, 04, ou les deux).
- **Le format :** la matrice tient sur une fiche d'une page (version PDF), avec le projet en bref.

## 2. Le projet en bref

### Le constat

*hypothèse à vérifier*

Les étudiants lisent de moins en moins les livres et les articles liés à leurs études, surtout pendant un projet. Ils se tournent vers des assistants d'IA. Ces assistants peuvent citer leurs sources, mais elles ne sont pas toujours fiables ni cohérentes avec ce qui est enseigné à l'ESSAI, et ils peuvent même inventer une réponse ou une référence (« hallucination »).

### La solution

Un assistant de recherche qui répond à partir des sources de l'ESSAI et indique précisément où lire : module, chapitre, page ou article. Il propose aussi le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté. Pour tous les étudiants, en priorité les 3A et leur PFE.

### Comment ça marche

Un graphe de connaissances relie trois couches et est interrogé par un système RAG associé à un LLM hébergé localement au sein de l'école :

1. Cours et TD, avec leurs corrigés
2. Livres de la bibliothèque, PFE et PFA
3. Articles scientifiques et nouveautés du domaine

## 3. La matrice SWOT

### Forces

*Ce qui rend l'idée solide · diagnostic interne (05)*

1. Un **graphe qui relie les contenus de l'ESSAI** (cours, livres, PFE, articles), avec la **source exacte** à chaque réponse. — *fort*
2. Un **LLM local** : les données restent à l'école, et les données personnelles sont prévues dès le départ. — *fort*
3. Une **mémoire durable** : les documents ne se perdent plus d'une promotion à l'autre. — *fort*
4. **Deux services que personne n'offre à l'ESSAI** : le pont vers les alumni et l'aide aux enseignants. — *moyen*
5. Une **équipe d'élèves en statistique**, proche des utilisateurs (elle les joint sans frais) et capable de mesurer la qualité des réponses. — *moyen*
6. Un **coût de fonctionnement faible**, sans abonnement. — *moyen*

### Faiblesses

*Ce qui la fragilise · diagnostic interne (05)*

1. Une **équipe de passage** : sans relève, l'outil s'arrêtera après notre départ, en 2028. — *fort*
2. **Aucun budget**, et un serveur avec carte graphique à trouver. — *fort*
3. Un **outil complexe**, encore à construire et à tester, par une équipe qui a **peu de temps**. — *fort*
4. Une **mise à jour exigeante**, après un gros travail pour réunir et préparer les documents. — *fort*
5. Un **périmètre large**, avec des compétences encore à acquérir. — *moyen*

### Opportunités

*Ce qui peut la porter · PESTEL (03) et Porter (04)*

1. Une **IA souveraine voulue par l'État** à l'université : stratégie 2026-2030, plan de l'UVT, et ELM, l'outil du ministère. — *fort* · 03
2. La **charte de l'UVT** demande des outils internes et des sources vérifiées : c'est ce que fait Research Studio. — *fort* · 03
3. Une **barrière à l'entrée en notre faveur** : sans l'école, personne ne peut réunir les contenus de l'ESSAI et la base alumni. — *fort* · 04
4. Des **modèles d'IA ouverts**, nombreux et gratuits : le LLM local devient possible, et leurs fournisseurs n'ont pas de pouvoir sur nous. — *fort* · 03, 04
5. L'**IA payante coûte cher** aux étudiants, et les offres gratuites des géants excluent la Tunisie : un outil gratuit de l'école a de la valeur. — *fort* · 03, 04
6. Beaucoup d'**articles en accès libre** (44 % en 2025) : moins de dépendance aux éditeurs. — *moyen* · 04

### Menaces

*Ce qui peut la freiner · PESTEL (03) et Porter (04)*

1. Des **concurrents gratuits, riches et rapides** : ChatGPT, Gemini Notebook, qui répond déjà avec ses sources, et ELM. — *fort* · 03, 04
2. Des **substituts gratuits et installés** : YouTube et les groupes de promo. — *fort* · 04
3. Des **clients puissants** : la direction décide seule, et les élèves peuvent partir sans frais. — *fort* · 04
4. Des **budgets publics serrés** : le financement du serveur est incertain. — *fort* · 03
5. Du **matériel d'IA plus cher** (pénurie de mémoire), chez un fournisseur presque en monopole (Nvidia). — *fort* · 03, 04
6. De **nouveaux entrants possibles** : une plateforme de l'université, ou un autre projet. — *moyen* · 04

## 4. Les points réunis

*Les numéros renvoient aux synthèses pour le SWOT des documents 03 et 04.*

- **Modèles d'IA ouverts :** PESTEL, opportunité 3, et Porter, opportunité 2.
- **IA payante trop chère :** PESTEL, opportunité 4, et Porter, opportunité 3.
- **Concurrents gratuits :** PESTEL, menace 4, et Porter, menace 1.
- **Matériel plus cher :** PESTEL, menace 2, et Porter, menace 3.

## À retenir

- Le SWOT réunit le **dedans** (05) et le **dehors** (03 et 04) sur une seule page : 6 forces, 5 faiblesses, 6 opportunités et 6 menaces.
- Les **forces de l'idée** rencontrent des **opportunités fortes** : IA souveraine, charte de l'UVT, et des contenus que personne d'autre ne peut réunir.
- Les **faiblesses de moyens** (argent, matériel, relève) rencontrent les **menaces les plus fortes** : budgets serrés, matériel plus cher, concurrents gratuits.
- **Prochaine étape :** la vision et la mission (étape 4 de la méthode).

## Sources

- ESSAI Learning — 03. Analyse PESTEL de ESSAI Research Studio, 18/11/2026 (synthèse pour le SWOT).
- ESSAI Learning — 04. Analyse des 5 forces de Porter de ESSAI Research Studio, 19/11/2026 (synthèse pour le SWOT).
- ESSAI Learning — 05. Diagnostic interne de ESSAI Research Studio, 22/11/2026 (synthèse pour le SWOT).
- Cours de Management des organisations : chapitre 3 (le SWOT, la méthode type).
