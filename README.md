# ESSAI Research Studio

**Projet de cours** de Management des organisations (2A), parcours 1, mené à l'ESSAI (École supérieure de la statistique et de l'analyse de l'information, Université de Carthage), avec Mme Lilia Trabelsi Masmoudi, enseignante du cours.

**Équipe** : Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine.

Le cahier des charges du cours propose plusieurs sujets. L'équipe a choisi ESSAI Learning : comment concevoir une plateforme de partage de ressources et d'e-learning qui réponde aux besoins des étudiants et des enseignants de l'ESSAI ?

Sa réponse s'appelle **ESSAI Research Studio** : un assistant de recherche qui s'appuie sur les sources de l'ESSAI (cours et TD corrigés, livres, PFE, articles) et indique où lire. Il repose sur un graphe de connaissances (les liens entre les notions et les documents), un système RAG (la recherche des passages utiles dans ces documents) et un LLM local (un modèle d'IA installé à l'école). Depuis la réorientation de décembre 2026, il ne remplace pas l'IA de l'étudiant : il prépare le prompt avec le contexte de l'ESSAI, l'étudiant le pose à l'IA de son choix (ChatGPT, Claude ou Gemini), puis vérifie la réponse dans le passage exact indiqué. La réponse directe en local reste possible si l'utilisateur la préfère.

Research Studio est réservé aux élèves (1A, 2A et 3A) et aux enseignants de l'ESSAI, pour un usage académique. Ses données restent sur un serveur local de l'école.

## La démarche

Le projet suit la méthode type du chapitre 3 du cours. Chaque étape a donné un document numéroté :

| N° | Étape |
|---|---|
| 03 | Analyse PESTEL (diagnostic externe) |
| 04 | Cinq forces de Porter (diagnostic externe) |
| 05 | Diagnostic interne |
| 06 | Matrice SWOT |
| 07 | Vision et mission |
| 08 | Objectifs stratégiques, tactiques et opérationnels |
| 09 | Choix de la stratégie |
| 10 | Plans et budget |

Le rapport final reprend ces huit documents. Chaque document existe en .md, qui fait référence, en PDF couleur et en version LaTeX noir et blanc ; le 08 et le 09 n'ont pas de PDF couleur.

Deux documents décrivent ensuite l'outil lui-même : le **cahier des charges fonctionnel** de Research Studio (7 décembre 2026, mis à jour le 8 décembre), établi selon la démarche de la norme NF EN 16271, et sa **fiche technique** (8 décembre 2026), un résumé de trois pages suivi de quatre annexes techniques. Ils existent en .md et en version LaTeX ; la fiche technique a aussi un PDF couleur.

## État au 8 décembre 2026

Le prototype a été présenté à la séance du 7 décembre 2026. Le 8 décembre 2026, les documents 03 à 10 ont été mis en cohérence avec le rapport, le cahier des charges fonctionnel et la fiche technique. La direction de l'ESSAI choisira l'option du serveur (A, proposée par l'équipe, ou B) et le financeur (l'ASIA, proposée par l'équipe, ou l'Université de Carthage), et Research Studio est présenté comme le complément de ChatGPT, Claude et Gemini. Les versions LaTeX ont pris la mise en page de la fiche technique.

## Contenu du dépôt

| Chemin | Contenu |
|---|---|
| `md/` | Sources .md des documents 03 à 10, du cahier des charges fonctionnel et de la fiche technique, avec leurs figures dans `md/figures/` |
| `PDF_couleur/` | PDF couleur des documents 03, 04, 05, 06, 07 et 10, et de la fiche technique |
| `LaTeX/` | Versions LaTeX noir et blanc (.tex et .pdf) des documents 03 à 10, du cahier des charges fonctionnel et de la fiche technique |
| `Rapport/` | Rapport final en PDF, et ses sources LaTeX dans `Rapport_LaTeX/` |
| `Outils-PDF/` | Scripts qui refont les PDF et les versions LaTeX à partir des .md, avec leur LISEZ-MOI |
| `prototype/` | Code du prototype de décembre 2026, sans aucun document |
| `Discussions/08_Objectifs/` | Documents de travail sur les objectifs, des 24 et 28 novembre 2026 |
| `Analyse_site_ESSAI/` | Analyse des actualités du site de l'ESSAI, du 28 septembre 2026 |
| `Cahier_des_charges_Projet_Management_des_Organisations_ESSAI.pdf` | Cahier des charges du cours, qui propose les sujets du projet |

## Refaire un PDF

Les commandes sont dans `Outils-PDF/LISEZ-MOI-outils.md`. Avant de changer le texte d'un .md, vérifier qu'avec l'ancien texte le script redonne exactement l'ancien PDF. Après chaque changement d'un .md, refaire son PDF couleur et sa version LaTeX. Les versions LaTeX se compilent avec XeLaTeX, trois fois de suite.

## Un historique reconstruit

L'historique de ce dépôt a été reconstruit après coup, le 6 décembre 2026, à partir des versions successives des documents. Chaque commit correspond à une étape du projet (une version de document ou une mise à jour), à la date où elle a eu lieu, à l'heure de Tunis :

- une version de document est datée de la création de son PDF, ou à défaut de son enregistrement ;
- quand plusieurs versions d'un document se suivent dans la même soirée de travail, le commit garde la dernière ;
- les sources .md et .tex entrent dans le dépôt quand elles ont été enregistrées, parfois après les premiers PDF.

Les notes de départ de l'équipe (documents 01 et 02, d'octobre et de novembre 2026) et les premières versions de la fiche SWOT, du 1er au 8 novembre, restent internes à l'équipe.

Les commits sont au nom de Mazzez Mohamed Amine, qui a reconstruit l'historique. Les documents sont le travail de toute l'équipe.
