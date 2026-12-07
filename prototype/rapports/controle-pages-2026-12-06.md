# Contrôle des pages citées en preuve

Graphe : /home/mazzez/studio/data/corpus-20261206-2256/graph (étape « 7-final »).

- Pages contrôlées (preuves des concepts et des outils) : 2050
- Réussite stricte (libellé ou alias tel quel, page ±1) : 1590 (77.6 %)
- Réussite en acceptant singulier/pluriel : 1648 (80.4 %)
- À part, `part_of` (titre du chapitre sur la page) : 7 sur 121
- Non contrôlées : {'scanné': 9, 'document exclu': 0}

| Relation | Pages | Strict | Souple |
|---|---|---|---|
| covers | 946 | 690 | 720 |
| evaluated_by | 20 | 20 | 20 |
| extends | 23 | 22 | 22 |
| implemented_by | 31 | 31 | 31 |
| is_a | 95 | 84 | 84 |
| part_of | 121 | 7 | 7 |
| prerequisite_of | 3 | 3 | 3 |
| related_to | 39 | 34 | 35 |
| taught_in | 597 | 456 | 474 |
| uses | 296 | 250 | 259 |

## Échecs (516, dont 114 part_of en fin de liste)

| Relation | Source → cible | Document | Page | Repère |
|---|---|---|---|---|
| covers | `document:article.llm.a-hybrid-rule-based-and-large` → `concept:extraction-information` | A Hybrid Rule-Based and Large | 3 / 200 | Extraction des acronymes et de leurs définitions |
| covers | `document:article.data-mining.a-graph-based-approach-for-sem` → `concept:graphe-connaissances` | A graph-based approach for sem | 21 / 162 | Expression explicite de relations en RDF |
| covers | `document:article.data-mining.a-graph-based-approach-for-sem` → `concept:graphe-connaissances` | A graph-based approach for sem | 22 / 162 | Expression explicite de relations en RDF |
| covers | `document:article.data-mining.a-graph-based-approach-for-sem` → `concept:sna` | A graph-based approach for sem | 47 / 162 | Relations d’amitié et recommandation à partir des liens |
| covers | `document:article.ml-dl.advancing-groundwater-modellin` → `concept:rnn` | Advancing Groundwater Modellin | 56 / 281 | Comparaison de modèles de séries en hydrologie |
| covers | `document:article.ml-dl.advancing-segmentation-and-cla` → `concept:reseau-de-neurones` | Advancing Segmentation and Cla | 3 / 152 | Apprentissage pour l’analyse d’images IRM |
| covers | `document:article.ml-dl.advancing-segmentation-and-cla` → `concept:reseau-de-neurones` | Advancing Segmentation and Cla | 4 / 152 | Apprentissage pour l’analyse d’images IRM |
| covers | `document:course.analyse-donnees.2-acp` → `concept:standardisation` | Analyse en composantes principales normée | 5 / 24 | Mise à l’échelle des variables |
| taught_in | `concept:standardisation` → `chapter:analyse-donnees.3.g` | Analyse en composantes principales normée | 5 / 24 | Mise à l’échelle des variables |
| covers | `document:course.analyse-donnees.2-acp` → `concept:cercle-des-correlations` | Analyse en composantes principales normée | 9 / 24 | Lecture de la carte des variables |
| taught_in | `concept:cercle-des-correlations` → `chapter:analyse-donnees.3.d` | Analyse en composantes principales normée | 9 / 24 | Lecture de la carte des variables |
| covers | `document:course.analyse-donnees.2-acp` → `concept:cercle-des-correlations` | Analyse en composantes principales normée | 10 / 24 | Lecture de la carte des variables |
| taught_in | `concept:cercle-des-correlations` → `chapter:analyse-donnees.3.d` | Analyse en composantes principales normée | 10 / 24 | Lecture de la carte des variables |
| covers | `document:course.analyse-donnees.3-afc` → `concept:test-independance-khi2` | Analyse factorielle des correspondances | 17 / 33 | Indépendance des variables et inertie de l’AFC |
| taught_in | `concept:test-independance-khi2` → `chapter:analyse-donnees.4.c` | Analyse factorielle des correspondances | 17 / 33 | Indépendance des variables et inertie de l’AFC |
| covers | `document:course.analyse-donnees.3-afc` → `concept:test-independance-khi2` | Analyse factorielle des correspondances | 23 / 33 | Indépendance des variables et inertie de l’AFC |
| taught_in | `concept:test-independance-khi2` → `chapter:analyse-donnees.4.c` | Analyse factorielle des correspondances | 23 / 33 | Indépendance des variables et inertie de l’AFC |
| covers | `document:course.analyse-donnees.3-afc` → `concept:test-independance-khi2` | Analyse factorielle des correspondances | 24 / 33 | Indépendance des variables et inertie de l’AFC |
| taught_in | `concept:test-independance-khi2` → `chapter:analyse-donnees.4.c` | Analyse factorielle des correspondances | 24 / 33 | Indépendance des variables et inertie de l’AFC |
| covers | `document:course.data-mining.afd-beamer` → `concept:dispersion-inter-intra` | Analyse factorielle discriminante | 7 / 47 | Dispersions interclasses et intraclasse |
| taught_in | `concept:dispersion-inter-intra` → `chapter:data-mining.3.a` | Analyse factorielle discriminante | 7 / 47 | Dispersions interclasses et intraclasse |
| covers | `document:course.data-mining.afd-beamer` → `concept:dispersion-inter-intra` | Analyse factorielle discriminante | 8 / 47 | Dispersions interclasses et intraclasse |
| taught_in | `concept:dispersion-inter-intra` → `chapter:data-mining.3.a` | Analyse factorielle discriminante | 8 / 47 | Dispersions interclasses et intraclasse |
| covers | `document:course.data-mining.afd-beamer` → `concept:dispersion-inter-intra` | Analyse factorielle discriminante | 9 / 47 | Dispersions interclasses et intraclasse |
| taught_in | `concept:dispersion-inter-intra` → `chapter:data-mining.3.a` | Analyse factorielle discriminante | 9 / 47 | Dispersions interclasses et intraclasse |
| covers | `document:course.data-mining.afd-beamer` → `concept:dispersion-inter-intra` | Analyse factorielle discriminante | 10 / 47 | Dispersions interclasses et intraclasse |
| taught_in | `concept:dispersion-inter-intra` → `chapter:data-mining.3.a` | Analyse factorielle discriminante | 10 / 47 | Dispersions interclasses et intraclasse |
| covers | `document:course.data-mining.afd-beamer` → `concept:analyse-discriminante` | Analyse factorielle discriminante | 11 / 47 | Objectifs descriptifs et décisionnels |
| taught_in | `concept:analyse-discriminante` → `chapter:data-mining.3` | Analyse factorielle discriminante | 11 / 47 | Objectifs descriptifs et décisionnels |
| covers | `document:course.data-mining.afd-beamer` → `concept:discriminante-quadratique` | Analyse factorielle discriminante | 26 / 47 | Analyse discriminante quadratique |
| taught_in | `concept:discriminante-quadratique` → `chapter:data-mining.3.c` | Analyse factorielle discriminante | 26 / 47 | Analyse discriminante quadratique |
| uses | `concept:discriminante-quadratique` → `concept:discriminante-bayesienne` | Analyse factorielle discriminante | 26 / 47 | Le cadre gaussien conduit à un score quadratique quand on autorise des covarianc |
| covers | `document:course.data-mining.afd-beamer` → `concept:discriminante-quadratique` | Analyse factorielle discriminante | 27 / 47 | Analyse discriminante quadratique |
| taught_in | `concept:discriminante-quadratique` → `chapter:data-mining.3.c` | Analyse factorielle discriminante | 27 / 47 | Analyse discriminante quadratique |
| uses | `concept:discriminante-quadratique` → `concept:discriminante-bayesienne` | Analyse factorielle discriminante | 27 / 47 | Le cadre gaussien conduit à un score quadratique quand on autorise des covarianc |
| covers | `document:course.data-mining.afd-beamer` → `concept:discriminante-quadratique` | Analyse factorielle discriminante | 28 / 47 | Analyse discriminante quadratique |
| taught_in | `concept:discriminante-quadratique` → `chapter:data-mining.3.c` | Analyse factorielle discriminante | 28 / 47 | Analyse discriminante quadratique |
| uses | `concept:discriminante-quadratique` → `concept:discriminante-bayesienne` | Analyse factorielle discriminante | 28 / 47 | Le cadre gaussien conduit à un score quadratique quand on autorise des covarianc |
| covers | `document:course.data-mining.afd-beamer` → `concept:matrice-de-confusion` | Analyse factorielle discriminante | 31 / 47 | Mesure de la qualité de l’affectation |
| taught_in | `concept:matrice-de-confusion` → `chapter:data-mining.3.c` | Analyse factorielle discriminante | 31 / 47 | Mesure de la qualité de l’affectation |
| covers | `document:course.data-mining.afd-beamer` → `concept:matrice-de-confusion` | Analyse factorielle discriminante | 32 / 47 | Mesure de la qualité de l’affectation |
| taught_in | `concept:matrice-de-confusion` → `chapter:data-mining.3.c` | Analyse factorielle discriminante | 32 / 47 | Mesure de la qualité de l’affectation |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:tableau-de-donnees` | Analyse factorielle d’un nuage de points | 6 / 15 | Lignes et colonnes de la matrice des données |
| taught_in | `concept:tableau-de-donnees` → `chapter:analyse-donnees.2.a` | Analyse factorielle d’un nuage de points | 6 / 15 | Lignes et colonnes de la matrice des données |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:centre-de-gravite` | Analyse factorielle d’un nuage de points | 8 / 15 | Moyennes pondérées et centrage |
| taught_in | `concept:centre-de-gravite` → `chapter:analyse-donnees.2.c` | Analyse factorielle d’un nuage de points | 8 / 15 | Moyennes pondérées et centrage |
| uses | `concept:matrice-de-variance` → `concept:centre-de-gravite` | Analyse factorielle d’un nuage de points | 8 / 15 | Les covariances sont des produits scalaires des colonnes après centrage. |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:matrice-de-variance` | Analyse factorielle d’un nuage de points | 9 / 15 | Covariances pondérées |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:standardisation` | Analyse factorielle d’un nuage de points | 9 / 15 | Centrage-réduction |
| taught_in | `concept:matrice-de-variance` → `chapter:analyse-donnees.2.e` | Analyse factorielle d’un nuage de points | 9 / 15 | Covariances pondérées |
| taught_in | `concept:standardisation` → `chapter:analyse-donnees.2.e` | Analyse factorielle d’un nuage de points | 9 / 15 | Centrage-réduction |
| uses | `concept:matrice-de-variance` → `concept:centre-de-gravite` | Analyse factorielle d’un nuage de points | 9 / 15 | Les covariances sont des produits scalaires des colonnes après centrage. |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:composantes-principales` | Analyse factorielle d’un nuage de points | 10 / 15 | Axes et coordonnées projetées |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:projecteur` | Analyse factorielle d’un nuage de points | 10 / 15 | Projection sur un sous-espace factoriel |
| taught_in | `concept:composantes-principales` → `chapter:analyse-donnees.3.b` | Analyse factorielle d’un nuage de points | 10 / 15 | Axes et coordonnées projetées |
| taught_in | `concept:projecteur` → `chapter:analyse-donnees.1.e` | Analyse factorielle d’un nuage de points | 10 / 15 | Projection sur un sous-espace factoriel |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:composantes-principales` | Analyse factorielle d’un nuage de points | 11 / 15 | Axes et coordonnées projetées |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:projecteur` | Analyse factorielle d’un nuage de points | 11 / 15 | Projection sur un sous-espace factoriel |
| taught_in | `concept:composantes-principales` → `chapter:analyse-donnees.3.b` | Analyse factorielle d’un nuage de points | 11 / 15 | Axes et coordonnées projetées |
| taught_in | `concept:projecteur` → `chapter:analyse-donnees.1.e` | Analyse factorielle d’un nuage de points | 11 / 15 | Projection sur un sous-espace factoriel |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:composantes-principales` | Analyse factorielle d’un nuage de points | 12 / 15 | Axes et coordonnées projetées |
| taught_in | `concept:composantes-principales` → `chapter:analyse-donnees.3.b` | Analyse factorielle d’un nuage de points | 12 / 15 | Axes et coordonnées projetées |
| covers | `document:course.analyse-donnees.1-analyse-factorielle` → `concept:decomposition-inertie` | Analyse factorielle d’un nuage de points | 13 / 15 | Taux par axe et taux cumulé |
| taught_in | `concept:decomposition-inertie` → `chapter:analyse-donnees.3.e` | Analyse factorielle d’un nuage de points | 13 / 15 | Taux par axe et taux cumulé |
| covers | `document:article.analyse-donnees.approche-holistique-de-diagnos` → `concept:tableau-de-donnees` | Approche holistique de diagnostic de strategies de maintenance basee sur l'analyse de donnees | 56 / 113 | Les champs décrivent chaque ordre de maintenance. Le tableau 5.9 présente ensuit |
| covers | `document:article.analyse-donnees.approche-holistique-de-diagnos` → `concept:tableau-de-donnees` | Approche holistique de diagnostic de strategies de maintenance basee sur l'analyse de donnees | 96 / 113 | Les champs décrivent chaque ordre de maintenance. Le tableau 5.9 présente ensuit |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:elagage-cout-complexite` | Arbres de décision | 24 / 60 | Élagage coût-complexité |
| taught_in | `concept:elagage-cout-complexite` → `chapter:data-mining.5.a` | Arbres de décision | 24 / 60 | Élagage coût-complexité |
| uses | `concept:elagage-cout-complexite` → `concept:validation-croisee` | Arbres de décision | 24 / 60 | La validation croisée sert à choisir la pénalité qui règle la taille de l’arbre. |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:elagage-cout-complexite` | Arbres de décision | 25 / 60 | Élagage coût-complexité |
| taught_in | `concept:elagage-cout-complexite` → `chapter:data-mining.5.a` | Arbres de décision | 25 / 60 | Élagage coût-complexité |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:elagage-cout-complexite` | Arbres de décision | 26 / 60 | Élagage coût-complexité |
| taught_in | `concept:elagage-cout-complexite` → `chapter:data-mining.5.a` | Arbres de décision | 26 / 60 | Élagage coût-complexité |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:impurete-noeud` | Arbres de décision | 36 / 60 | Impureté d’un nœud |
| taught_in | `concept:impurete-noeud` → `chapter:data-mining.5.b` | Arbres de décision | 36 / 60 | Impureté d’un nœud |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:impurete-noeud` | Arbres de décision | 37 / 60 | Impureté d’un nœud |
| taught_in | `concept:impurete-noeud` → `chapter:data-mining.5.b` | Arbres de décision | 37 / 60 | Impureté d’un nœud |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:impurete-noeud` | Arbres de décision | 38 / 60 | Impureté d’un nœud |
| taught_in | `concept:impurete-noeud` → `chapter:data-mining.5.b` | Arbres de décision | 38 / 60 | Impureté d’un nœud |
| covers | `document:course.data-mining.arbres-beamer-2020` → `concept:impurete-noeud` | Arbres de décision | 39 / 60 | Impureté d’un nœud |
| taught_in | `concept:impurete-noeud` → `chapter:data-mining.5.b` | Arbres de décision | 39 / 60 | Impureté d’un nœud |
| covers | `document:course.ml-dl.dl-3` → `concept:transfert-apprentissage` | Architectures de CNN et classification d’images | 3 / 43 | Transfert d’apprentissage |
| taught_in | `concept:transfert-apprentissage` → `chapter:ml-dl.4.c` | Architectures de CNN et classification d’images | 3 / 43 | Transfert d’apprentissage |
| covers | `document:course.ml-dl.dl-3` → `concept:resnet` | Architectures de CNN et classification d’images | 33 / 43 | Réseau résiduel |
| is_a | `concept:resnet` → `concept:cnn` | Architectures de CNN et classification d’images | 33 / 43 | Le ResNet du cours est un CNN constitué de blocs résiduels. |
| taught_in | `concept:resnet` → `chapter:ml-dl.4.b` | Architectures de CNN et classification d’images | 33 / 43 | Réseau résiduel |
| covers | `document:course.ml-dl.dl-3-1` → `concept:transfert-apprentissage` | Architectures de CNN et classification d’images (copie) | 3 / 43 | Réutilisation des poids |
| covers | `document:course.ml-dl.dl-3-1` → `concept:resnet` | Architectures de CNN et classification d’images (copie) | 33 / 43 | Blocs résiduels |
| covers | `document:article.llm.nips-2017-attention-is-all-you-need-paper` → `concept:attention-croisee` | Attention Is All You Need | 3 / 11 | Attention entre encodeur et décodeur |
| covers | `document:article.llm.nips-2017-attention-is-all-you-need-paper` → `concept:attention-croisee` | Attention Is All You Need | 5 / 11 | Attention entre encodeur et décodeur |
| covers | `document:course.data-mining.rf-beamer-2017` → `concept:biais-variance` | Bagging et forêts aléatoires | 9 / 25 | Effet de l’agrégation sur biais et variance |
| taught_in | `concept:biais-variance` → `chapter:data-mining.6.a` | Bagging et forêts aléatoires | 9 / 25 | Effet de l’agrégation sur biais et variance |
| covers | `document:course.data-mining.rf-beamer-2017` → `concept:biais-variance` | Bagging et forêts aléatoires | 10 / 25 | Effet de l’agrégation sur biais et variance |
| taught_in | `concept:biais-variance` → `chapter:data-mining.6.a` | Bagging et forêts aléatoires | 10 / 25 | Effet de l’agrégation sur biais et variance |
| covers | `document:article.ml-dl.bankruptcy-prediction-a-frame` → `concept:boosting-gradient` | Bankruptcy Prediction A Frame | 3 / 206 | XGBoost comme modèle comparatif |
| covers | `document:course.analyse-donnees.5-classification` → `concept:partition` | Classification automatique | 4 / 81 | Répartition en groupes |
| taught_in | `concept:partition` → `chapter:analyse-donnees.6.a` | Classification automatique | 4 / 81 | Répartition en groupes |
| covers | `document:course.analyse-donnees.5-classification` → `concept:classification-hierarchique` | Classification automatique | 10 / 81 | Fusions successives et hiérarchie |
| taught_in | `concept:classification-hierarchique` → `chapter:analyse-donnees.6.b` | Classification automatique | 10 / 81 | Fusions successives et hiérarchie |
| covers | `document:course.analyse-donnees.5-classification` → `concept:classification-hierarchique` | Classification automatique | 11 / 81 | Fusions successives et hiérarchie |
| taught_in | `concept:classification-hierarchique` → `chapter:analyse-donnees.6.b` | Classification automatique | 11 / 81 | Fusions successives et hiérarchie |
| covers | `document:course.analyse-donnees.5-classification` → `concept:silhouette` | Classification automatique | 41 / 81 | Indice de silhouette |
| covers | `document:course.analyse-donnees.5-classification` → `concept:silhouette` | Classification automatique | 41 / 81 | Critère interne de choix des groupes |
| taught_in | `concept:silhouette` → `chapter:analyse-donnees.6.d` | Classification automatique | 41 / 81 | Indice de silhouette |
| taught_in | `concept:silhouette` → `chapter:data-mining.2.d` | Classification automatique | 41 / 81 | Critère interne de choix des groupes |
| covers | `document:course.analyse-donnees.5-classification` → `concept:silhouette` | Classification automatique | 42 / 81 | Indice de silhouette |
| covers | `document:course.analyse-donnees.5-classification` → `concept:silhouette` | Classification automatique | 42 / 81 | Critère interne de choix des groupes |
| taught_in | `concept:silhouette` → `chapter:analyse-donnees.6.d` | Classification automatique | 42 / 81 | Indice de silhouette |
| taught_in | `concept:silhouette` → `chapter:data-mining.2.d` | Classification automatique | 42 / 81 | Critère interne de choix des groupes |
| covers | `document:course.analyse-donnees.5-classification` → `concept:calinski-harabasz` | Classification automatique | 43 / 81 | Indice de Calinski-Harabasz |
| taught_in | `concept:calinski-harabasz` → `chapter:analyse-donnees.6.d` | Classification automatique | 43 / 81 | Indice de Calinski-Harabasz |
| covers | `document:course.analyse-donnees.5-classification` → `concept:melange-gaussien` | Classification automatique | 74 / 81 | Mélange gaussien |
| covers | `document:course.analyse-donnees.5-classification` → `concept:melange-gaussien` | Classification automatique | 74 / 81 | Mélange et classification probabiliste |
| taught_in | `concept:melange-gaussien` → `chapter:analyse-donnees.6.i` | Classification automatique | 74 / 81 | Mélange gaussien |
| taught_in | `concept:melange-gaussien` → `chapter:data-mining.2.f` | Classification automatique | 74 / 81 | Mélange et classification probabiliste |
| covers | `document:article.data-mining.critical-success-factors-in-da` → `concept:arbre-de-classification` | Critical success factors in data mining projects. | 95 / 132 | Évaluation de facteurs de réussite avec un arbre |
| covers | `document:article.data-mining.critical-success-factors-in-da` → `concept:arbre-de-classification` | Critical success factors in data mining projects. | 96 / 132 | Évaluation de facteurs de réussite avec un arbre |
| covers | `document:exercises.ml-dl.dm-tp1-acp` → `concept:classification-automatique` | DM-TP1 ACP | 1 / 1 | Classification sur les facteurs |
| covers | `document:article.data-mining.tashea-datamining-2020` → `concept:tableau-de-donnees` | Data Mining | 2 / 3 | L’article illustre le choix de variables décrivant les affaires judiciaires, don |
| covers | `document:article.data-mining.lovell-datamining-1983` → `concept:regression-lineaire` | Data Mining | 3 / 13 | Effets du choix de variables sur l’inférence |
| covers | `document:article.data-mining.tashea-datamining-2020` → `concept:tableau-de-donnees` | Data Mining | 3 / 3 | L’article illustre le choix de variables décrivant les affaires judiciaires, don |
| covers | `document:article.data-mining.lovell-datamining-1983` → `concept:regression-lineaire` | Data Mining | 4 / 13 | Effets du choix de variables sur l’inférence |
| covers | `document:article.data-mining.hand-dataminingstatistics-1998` → `concept:apprentissage-supervise` | Data Mining: Statistics and More? | 6 / 8 | Comparaison des familles de méthodes |
| covers | `document:article.data-mining.hand-dataminingstatistics-1998` → `concept:classification-automatique` | Data Mining: Statistics and More? | 6 / 8 | Analyse de groupes parmi les objectifs globaux |
| covers | `document:article.ml-dl.deep-reinforcement-learning-in` → `concept:renforcement` | Deep Reinforcement Learning in Software Engineering: Empirical Insights and Practical Guidelines | 6 / 207 | Évaluation du renforcement pour des tâches de test de logiciels |
| covers | `document:article.ml-dl.deployment-aware-deep-learning` → `concept:resnet` | Deployment-Aware Deep Learning | 20 / 208 | Emploi de blocs résiduels dans un détecteur |
| covers | `document:article.ml-dl.empowering-deep-learning-with` → `concept:reseau-de-neurones` | Empowering Deep Learning with | 4 / 206 | Apprentissage avec données à structure de graphe |
| covers | `document:course.ml-dl.dl-1` → `concept:momentum` | Entraînement des réseaux profonds | 4 / 26 | Descente avec momentum |
| taught_in | `concept:momentum` → `chapter:ml-dl.2.a` | Entraînement des réseaux profonds | 4 / 26 | Descente avec momentum |
| covers | `document:article.llm.evaluating-and-improving-large` → `concept:alignement-preferences` | Evaluating and Improving Large Language Models in Hard-to-Verify Domains | 1 / 209 | Évaluation de la conformité aux jugements humains |
| covers | `document:article.llm.evaluating-and-improving-large` → `concept:distillation` | Evaluating and Improving Large Language Models in Hard-to-Verify Domains | 1 / 209 | Supervision de petits modèles de résumé |
| covers | `document:article.llm.evaluating-and-improving-large` → `concept:resume-automatique` | Evaluating and Improving Large Language Models in Hard-to-Verify Domains | 1 / 209 | Évaluation de résumés |
| covers | `document:article.llm.evaluating-and-improving-large` → `concept:alignement-preferences` | Evaluating and Improving Large Language Models in Hard-to-Verify Domains | 13 / 209 | Évaluation de la conformité aux jugements humains |
| covers | `document:article.llm.evaluating-and-improving-large` → `concept:resume-automatique` | Evaluating and Improving Large Language Models in Hard-to-Verify Domains | 13 / 209 | Évaluation de résumés |
| covers | `document:exercises.analyse-donnees.ex-ad-19` → `concept:interpretation-classes` | Ex-ad-19 | 4 / 5 | Variables caractéristiques des groupes |
| covers | `document:exercises.analyse-donnees.ex-ad-19-corrige` → `concept:interpretation-classes` | Ex-ad-19-Corrigé | 3 / 3 | Interprétation des classes de pays |
| covers | `document:exercises.ml-dl.exam-ml-23-24-correction` → `concept:cnn` | Examen de Machine Learning 23-24 | 3 / 5 | Analyse d’architectures convolutives |
| covers | `document:article.data-mining.exploring-user-guided-external` → `concept:importance-variables` | Exploring user-guided external | 40 / 125 | Le gain d’information sert à classer 128 attributs selon leur capacité à disting |
| covers | `document:article.data-mining.exploring-user-guided-external` → `concept:tableau-de-contingence` | Exploring user-guided external | 40 / 125 | Le tableau croisé donne les effectifs de ménages selon le statut tabagique et le |
| covers | `document:article.data-mining.exploring-user-guided-external` → `concept:importance-variables` | Exploring user-guided external | 42 / 125 | Le gain d’information sert à classer 128 attributs selon leur capacité à disting |
| covers | `document:article.ml-dl.institute-machinelearning-2023` → `concept:prediction-token` | Institute-MACHINELEARNING-2023 | 2 / 2 | Prédiction du mot suivant comme exemple d’apprentissage |
| covers | `document:course.ml-dl.dl-0-vf` → `concept:sigmoide` | Introduction au Deep Learning | 13 / 52 | Fonction sigmoïde |
| taught_in | `concept:sigmoide` → `chapter:ml-dl.1.c` | Introduction au Deep Learning | 13 / 52 | Fonction sigmoïde |
| covers | `document:course.ml-dl.dl-0-vf` → `concept:sigmoide` | Introduction au Deep Learning | 23 / 52 | Fonction sigmoïde |
| taught_in | `concept:sigmoide` → `chapter:ml-dl.1.c` | Introduction au Deep Learning | 23 / 52 | Fonction sigmoïde |
| covers | `document:course.ml-dl.rl-1` → `concept:retour-actualise` | Introduction au reinforcement learning | 20 / 52 | Retour actualisé |
| taught_in | `concept:retour-actualise` → `chapter:ml-dl.5.a` | Introduction au reinforcement learning | 20 / 52 | Retour actualisé |
| uses | `concept:fonction-valeur` → `concept:retour-actualise` | Introduction au reinforcement learning | 20 / 52 | La valeur d’un état est le retour futur attendu sous une politique. |
| covers | `document:course.ml-dl.rl-1` → `concept:fonction-valeur` | Introduction au reinforcement learning | 35 / 52 | Fonction de valeur et action-valeur |
| taught_in | `concept:fonction-valeur` → `chapter:ml-dl.5.c` | Introduction au reinforcement learning | 35 / 52 | Fonction de valeur et action-valeur |
| uses | `concept:bellman` → `concept:fonction-valeur` | Introduction au reinforcement learning | 35 / 52 | L’équation exprime les valeurs optimales en fonction des valeurs futures. |
| uses | `concept:fonction-valeur` → `concept:retour-actualise` | Introduction au reinforcement learning | 35 / 52 | La valeur d’un état est le retour futur attendu sous une politique. |
| covers | `document:course.ml-dl.rl-1` → `concept:fonction-valeur` | Introduction au reinforcement learning | 36 / 52 | Fonction de valeur et action-valeur |
| taught_in | `concept:fonction-valeur` → `chapter:ml-dl.5.c` | Introduction au reinforcement learning | 36 / 52 | Fonction de valeur et action-valeur |
| covers | `document:article.ml-dl.investigating-the-use-of-bayes` → `concept:apprentissage-supervise` | Investigating the Use of Bayes | 5 / 119 | Prévision à partir de données étiquetées |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:sigmoide` | La régression logistique | 5 / 47 | Du score à la probabilité |
| taught_in | `concept:sigmoide` → `chapter:data-mining.4.a` | La régression logistique | 5 / 47 | Du score à la probabilité |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:sigmoide` | La régression logistique | 7 / 47 | Du score à la probabilité |
| taught_in | `concept:sigmoide` → `chapter:data-mining.4.a` | La régression logistique | 7 / 47 | Du score à la probabilité |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:sigmoide` | La régression logistique | 8 / 47 | Du score à la probabilité |
| taught_in | `concept:sigmoide` → `chapter:data-mining.4.a` | La régression logistique | 8 / 47 | Du score à la probabilité |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:maximum-vraisemblance` | La régression logistique | 15 / 47 | Estimation du modèle |
| taught_in | `concept:maximum-vraisemblance` → `chapter:data-mining.4.b` | La régression logistique | 15 / 47 | Estimation du modèle |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:test-rapport-vraisemblance` | La régression logistique | 21 / 47 | Test du rapport de vraisemblance |
| taught_in | `concept:test-rapport-vraisemblance` → `chapter:data-mining.4.c` | La régression logistique | 21 / 47 | Test du rapport de vraisemblance |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:test-rapport-vraisemblance` | La régression logistique | 22 / 47 | Test du rapport de vraisemblance |
| taught_in | `concept:test-rapport-vraisemblance` → `chapter:data-mining.4.c` | La régression logistique | 22 / 47 | Test du rapport de vraisemblance |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:test-rapport-vraisemblance` | La régression logistique | 23 / 47 | Test du rapport de vraisemblance |
| taught_in | `concept:test-rapport-vraisemblance` → `chapter:data-mining.4.c` | La régression logistique | 23 / 47 | Test du rapport de vraisemblance |
| covers | `document:course.data-mining.rl-beamer-2020` → `concept:test-rapport-vraisemblance` | La régression logistique | 24 / 47 | Test du rapport de vraisemblance |
| taught_in | `concept:test-rapport-vraisemblance` → `chapter:data-mining.4.c` | La régression logistique | 24 / 47 | Test du rapport de vraisemblance |
| covers | `document:course.llm.first-course` → `concept:analyse-sentiment` | Large Language Models — I. Transformers | 3 / 100 | Analyse de sentiment |
| taught_in | `concept:analyse-sentiment` → `chapter:ai-nlp.1.a` | Large Language Models — I. Transformers | 3 / 100 | Analyse de sentiment |
| covers | `document:course.llm.first-course` → `concept:tokenisation-mots` | Large Language Models — I. Transformers | 10 / 100 | Tokenisation par mots |
| taught_in | `concept:tokenisation-mots` → `chapter:ai-nlp.2.a` | Large Language Models — I. Transformers | 10 / 100 | Tokenisation par mots |
| covers | `document:course.llm.first-course` → `concept:tokenisation-caracteres` | Large Language Models — I. Transformers | 11 / 100 | Tokenisation par caractères |
| taught_in | `concept:tokenisation-caracteres` → `chapter:ai-nlp.2.a` | Large Language Models — I. Transformers | 11 / 100 | Tokenisation par caractères |
| covers | `document:course.llm.first-course` → `concept:tokenisation-sous-mots` | Large Language Models — I. Transformers | 12 / 100 | Tokenisation en sous-mots |
| taught_in | `concept:tokenisation-sous-mots` → `chapter:ai-nlp.2.a` | Large Language Models — I. Transformers | 12 / 100 | Tokenisation en sous-mots |
| covers | `document:course.llm.first-course` → `concept:analyse-sentiment` | Large Language Models — I. Transformers | 36 / 100 | Analyse de sentiment |
| covers | `document:course.llm.first-course` → `concept:classification-texte` | Large Language Models — I. Transformers | 36 / 100 | Classification de textes |
| taught_in | `concept:analyse-sentiment` → `chapter:ai-nlp.1.a` | Large Language Models — I. Transformers | 36 / 100 | Analyse de sentiment |
| taught_in | `concept:classification-texte` → `chapter:ai-nlp.4.a` | Large Language Models — I. Transformers | 36 / 100 | Classification de textes |
| uses | `concept:classification-texte` → `concept:apprentissage-supervise` | Large Language Models — I. Transformers | 36 / 100 | Le réseau présenté associe une représentation de la séquence à une classe cible. |
| covers | `document:course.llm.first-course` → `concept:attention` | Large Language Models — I. Transformers | 39 / 100 | Mécanisme d’attention |
| covers | `document:course.llm.first-course` → `concept:traduction-automatique` | Large Language Models — I. Transformers | 39 / 100 | Traduction automatique |
| taught_in | `concept:attention` → `chapter:ai-nlp.4.b` | Large Language Models — I. Transformers | 39 / 100 | Mécanisme d’attention |
| taught_in | `concept:traduction-automatique` → `chapter:ai-nlp.5` | Large Language Models — I. Transformers | 39 / 100 | Traduction automatique |
| covers | `document:course.llm.first-course` → `concept:encodeur-decodeur` | Large Language Models — I. Transformers | 49 / 100 | Architecture encodeur-décodeur |
| covers | `document:course.llm.first-course` → `concept:encodeur-decodeur` | Large Language Models — I. Transformers | 49 / 100 | Traduction et assemblage des couches |
| covers | `document:course.llm.first-course` → `concept:traduction-automatique` | Large Language Models — I. Transformers | 49 / 100 | Traduction automatique |
| taught_in | `concept:encodeur-decodeur` → `chapter:ai-nlp.5.a` | Large Language Models — I. Transformers | 49 / 100 | Architecture encodeur-décodeur |
| taught_in | `concept:encodeur-decodeur` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 49 / 100 | Traduction et assemblage des couches |
| taught_in | `concept:traduction-automatique` → `chapter:ai-nlp.5` | Large Language Models — I. Transformers | 49 / 100 | Traduction automatique |
| uses | `concept:encodeur-decodeur` → `concept:attention-croisee` | Large Language Models — I. Transformers | 49 / 100 | Dans le Transformer de traduction, le décodeur interroge l’encodeur par attentio |
| uses | `concept:traduction-automatique` → `concept:encodeur-decodeur` | Large Language Models — I. Transformers | 49 / 100 | L’exemple transforme le texte source en représentation puis génère le texte cibl |
| covers | `document:course.llm.first-course` → `concept:attention-croisee` | Large Language Models — I. Transformers | 50 / 100 | Attention croisée |
| is_a | `concept:attention-croisee` → `concept:attention` | Large Language Models — I. Transformers | 50 / 100 | L’attention encodeur-décodeur combine les informations de deux flux distincts. |
| taught_in | `concept:attention-croisee` → `chapter:ai-nlp.5.b` | Large Language Models — I. Transformers | 50 / 100 | Attention croisée |
| covers | `document:course.llm.first-course` → `concept:attention-multi-tetes` | Large Language Models — I. Transformers | 54 / 100 | Attention multi-têtes |
| covers | `document:course.llm.first-course` → `concept:transformer` | Large Language Models — I. Transformers | 54 / 100 | Transformer |
| covers | `document:course.llm.first-course` → `concept:transformer` | Large Language Models — I. Transformers | 54 / 100 | Transformer et traduction |
| taught_in | `concept:attention-multi-tetes` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 54 / 100 | Attention multi-têtes |
| taught_in | `concept:transformer` → `chapter:ai-nlp.5.a` | Large Language Models — I. Transformers | 54 / 100 | Transformer et traduction |
| taught_in | `concept:transformer` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 54 / 100 | Transformer |
| uses | `concept:transformer` → `concept:attention-multi-tetes` | Large Language Models — I. Transformers | 54 / 100 | Les blocs du Transformer effectuent plusieurs attentions en parallèle. |
| uses | `concept:transformer` → `concept:layer-normalization` | Large Language Models — I. Transformers | 54 / 100 | Le Transformer présenté normalise les activations à l’intérieur de ses blocs. |
| covers | `document:course.llm.first-course` → `concept:encodage-position` | Large Language Models — I. Transformers | 55 / 100 | Encodage positionnel |
| covers | `document:course.llm.first-course` → `concept:encodage-position` | Large Language Models — I. Transformers | 55 / 100 | Positions dans les deux séquences |
| taught_in | `concept:encodage-position` → `chapter:ai-nlp.5.a` | Large Language Models — I. Transformers | 55 / 100 | Positions dans les deux séquences |
| taught_in | `concept:encodage-position` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 55 / 100 | Encodage positionnel |
| covers | `document:course.llm.first-course` → `concept:attention-croisee` | Large Language Models — I. Transformers | 56 / 100 | Attention croisée |
| covers | `document:course.llm.first-course` → `concept:transformer` | Large Language Models — I. Transformers | 56 / 100 | Transformer |
| covers | `document:course.llm.first-course` → `concept:transformer` | Large Language Models — I. Transformers | 56 / 100 | Transformer et traduction |
| is_a | `concept:attention-croisee` → `concept:attention` | Large Language Models — I. Transformers | 56 / 100 | L’attention encodeur-décodeur combine les informations de deux flux distincts. |
| taught_in | `concept:attention-croisee` → `chapter:ai-nlp.5.b` | Large Language Models — I. Transformers | 56 / 100 | Attention croisée |
| taught_in | `concept:transformer` → `chapter:ai-nlp.5.a` | Large Language Models — I. Transformers | 56 / 100 | Transformer et traduction |
| taught_in | `concept:transformer` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 56 / 100 | Transformer |
| uses | `concept:transformer` → `concept:layer-normalization` | Large Language Models — I. Transformers | 56 / 100 | Le Transformer présenté normalise les activations à l’intérieur de ses blocs. |
| covers | `document:course.llm.first-course` → `concept:attention-causale` | Large Language Models — I. Transformers | 60 / 100 | Attention causale |
| taught_in | `concept:attention-causale` → `chapter:llm.1.b` | Large Language Models — I. Transformers | 60 / 100 | Attention causale |
| covers | `document:course.llm.second-session` → `concept:lois-echelle` | Large Language Models — II. Large Language Models | 21 / 135 | Lois d’échelle des modèles de langage |
| related_to | `concept:lois-echelle` → `concept:llm` | Large Language Models — II. Large Language Models | 21 / 135 | Le cours compare l’effet de la taille des modèles et des quantités de données su |
| taught_in | `concept:lois-echelle` → `chapter:llm.2.b` | Large Language Models — II. Large Language Models | 21 / 135 | Lois d’échelle des modèles de langage |
| related_to | `concept:lois-echelle` → `concept:llm` | Large Language Models — II. Large Language Models | 22 / 135 | Le cours compare l’effet de la taille des modèles et des quantités de données su |
| related_to | `concept:lois-echelle` → `concept:llm` | Large Language Models — II. Large Language Models | 23 / 135 | Le cours compare l’effet de la taille des modèles et des quantités de données su |
| covers | `document:course.llm.second-session` → `concept:lois-echelle` | Large Language Models — II. Large Language Models | 24 / 135 | Lois d’échelle des modèles de langage |
| related_to | `concept:lois-echelle` → `concept:llm` | Large Language Models — II. Large Language Models | 24 / 135 | Le cours compare l’effet de la taille des modèles et des quantités de données su |
| taught_in | `concept:lois-echelle` → `chapter:llm.2.b` | Large Language Models — II. Large Language Models | 24 / 135 | Lois d’échelle des modèles de langage |
| covers | `document:course.llm.second-session` → `concept:lois-echelle` | Large Language Models — II. Large Language Models | 25 / 135 | Lois d’échelle des modèles de langage |
| taught_in | `concept:lois-echelle` → `chapter:llm.2.b` | Large Language Models — II. Large Language Models | 25 / 135 | Lois d’échelle des modèles de langage |
| covers | `document:course.llm.second-session` → `concept:llm` | Large Language Models — II. Large Language Models | 30 / 135 | Grand modèle de langage |
| taught_in | `concept:llm` → `chapter:llm.2` | Large Language Models — II. Large Language Models | 30 / 135 | Grand modèle de langage |
| covers | `document:course.llm.second-session` → `concept:rope` | Large Language Models — II. Large Language Models | 70 / 135 | Embeddings positionnels rotatifs |
| is_a | `concept:rope` → `concept:encodage-position` | Large Language Models — II. Large Language Models | 70 / 135 | RoPE code les positions par rotation des requêtes et clés. |
| taught_in | `concept:rope` → `chapter:llm.3.b` | Large Language Models — II. Large Language Models | 70 / 135 | Embeddings positionnels rotatifs |
| uses | `concept:rope` → `concept:matrice` | Large Language Models — II. Large Language Models | 70 / 135 | Les positions servent à calculer des matrices de rotation appliquées aux composa |
| covers | `document:course.llm.second-session` → `concept:attention-fenetre` | Large Language Models — II. Large Language Models | 72 / 135 | Attention à fenêtre glissante |
| is_a | `concept:attention-fenetre` → `concept:auto-attention` | Large Language Models — II. Large Language Models | 72 / 135 | Les tokens s’observent au sein de la séquence sous un masque de voisinage. |
| taught_in | `concept:attention-fenetre` → `chapter:llm.3.b` | Large Language Models — II. Large Language Models | 72 / 135 | Attention à fenêtre glissante |
| covers | `document:course.llm.second-session` → `concept:gqa` | Large Language Models — II. Large Language Models | 77 / 135 | Attention à requêtes groupées |
| extends | `concept:gqa` → `concept:attention-multi-tetes` | Large Language Models — II. Large Language Models | 77 / 135 | Les têtes de requête partagent clés et valeurs par groupes. |
| taught_in | `concept:gqa` → `chapter:llm.3.b` | Large Language Models — II. Large Language Models | 77 / 135 | Attention à requêtes groupées |
| covers | `document:course.llm.second-session` → `concept:echantillonnage-token` | Large Language Models — II. Large Language Models | 103 / 135 | Échantillonnage de tokens |
| taught_in | `concept:echantillonnage-token` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 103 / 135 | Échantillonnage de tokens |
| uses | `concept:echantillonnage-token` → `concept:prediction-token` | Large Language Models — II. Large Language Models | 103 / 135 | Le tirage du prochain token part de la distribution estimée par le modèle. |
| covers | `document:course.llm.second-session` → `concept:echantillonnage-token` | Large Language Models — II. Large Language Models | 104 / 135 | Échantillonnage de tokens |
| taught_in | `concept:echantillonnage-token` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 104 / 135 | Échantillonnage de tokens |
| uses | `concept:echantillonnage-token` → `concept:prediction-token` | Large Language Models — II. Large Language Models | 104 / 135 | Le tirage du prochain token part de la distribution estimée par le modèle. |
| covers | `document:course.llm.second-session` → `concept:echantillonnage-token` | Large Language Models — II. Large Language Models | 105 / 135 | Échantillonnage de tokens |
| taught_in | `concept:echantillonnage-token` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 105 / 135 | Échantillonnage de tokens |
| covers | `document:course.llm.second-session` → `concept:softmax` | Large Language Models — II. Large Language Models | 106 / 135 | Des logits à la distribution |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 106 / 135 | Température de génération |
| taught_in | `concept:softmax` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 106 / 135 | Des logits à la distribution |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 106 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 106 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 106 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:softmax` | Large Language Models — II. Large Language Models | 107 / 135 | Des logits à la distribution |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 107 / 135 | Température de génération |
| taught_in | `concept:softmax` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 107 / 135 | Des logits à la distribution |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 107 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 107 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 107 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:softmax` | Large Language Models — II. Large Language Models | 108 / 135 | Des logits à la distribution |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 108 / 135 | Température de génération |
| taught_in | `concept:softmax` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 108 / 135 | Des logits à la distribution |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 108 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 108 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 108 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:softmax` | Large Language Models — II. Large Language Models | 109 / 135 | Des logits à la distribution |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 109 / 135 | Température de génération |
| taught_in | `concept:softmax` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 109 / 135 | Des logits à la distribution |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 109 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 109 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 109 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 110 / 135 | Température de génération |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 110 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 110 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 110 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:temperature` | Large Language Models — II. Large Language Models | 111 / 135 | Température de génération |
| taught_in | `concept:temperature` → `chapter:llm.4.a` | Large Language Models — II. Large Language Models | 111 / 135 | Température de génération |
| uses | `concept:echantillonnage-token` → `concept:temperature` | Large Language Models — II. Large Language Models | 111 / 135 | La température modifie la concentration des probabilités avant le tirage. |
| uses | `concept:temperature` → `concept:softmax` | Large Language Models — II. Large Language Models | 111 / 135 | Le cours redimensionne les logits avant la normalisation exponentielle qui fixe  |
| covers | `document:course.llm.second-session` → `concept:fenetre-contexte` | Large Language Models — II. Large Language Models | 129 / 135 | Fenêtre de contexte |
| taught_in | `concept:fenetre-contexte` → `chapter:llm.4.b` | Large Language Models — II. Large Language Models | 129 / 135 | Fenêtre de contexte |
| is_a | `concept:sft` → `concept:apprentissage-supervise` | Large Language Models — III. LLM Training & Fine Tuning | 39 / 150 | L’affinage optimise les prédictions sur des paires qui contiennent une réponse a |
| is_a | `concept:sft` → `concept:apprentissage-supervise` | Large Language Models — III. LLM Training & Fine Tuning | 40 / 150 | L’affinage optimise les prédictions sur des paires qui contiennent une réponse a |
| is_a | `concept:sft` → `concept:apprentissage-supervise` | Large Language Models — III. LLM Training & Fine Tuning | 41 / 150 | L’affinage optimise les prédictions sur des paires qui contiennent une réponse a |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:quantification-poids` | Large Language Models — III. LLM Training & Fine Tuning | 61 / 150 | Quantification des poids |
| taught_in | `concept:quantification-poids` → `chapter:llm.6.b` | Large Language Models — III. LLM Training & Fine Tuning | 61 / 150 | Quantification des poids |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 89 / 150 | Alignement sur les préférences |
| taught_in | `concept:alignement-preferences` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 89 / 150 | Alignement sur les préférences |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 90 / 150 | Alignement sur les préférences |
| taught_in | `concept:alignement-preferences` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 90 / 150 | Alignement sur les préférences |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 91 / 150 | Alignement sur les préférences |
| taught_in | `concept:alignement-preferences` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 91 / 150 | Alignement sur les préférences |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 92 / 150 | Alignement sur les préférences |
| is_a | `concept:rlhf` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 92 / 150 | Les comparaisons humaines servent à construire un signal d’alignement. |
| taught_in | `concept:alignement-preferences` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 92 / 150 | Alignement sur les préférences |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:alignement-preferences` | Large Language Models — III. LLM Training & Fine Tuning | 93 / 150 | Alignement sur les préférences |
| taught_in | `concept:alignement-preferences` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 93 / 150 | Alignement sur les préférences |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:modele-recompense` | Large Language Models — III. LLM Training & Fine Tuning | 100 / 150 | Modèle de récompense |
| taught_in | `concept:modele-recompense` → `chapter:llm.7.a` | Large Language Models — III. LLM Training & Fine Tuning | 100 / 150 | Modèle de récompense |
| uses | `concept:modele-recompense` → `concept:apprentissage-supervise` | Large Language Models — III. LLM Training & Fine Tuning | 100 / 150 | Le modèle de récompense apprend sur des paires dont l’ordre de préférence consti |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:rlhf` | Large Language Models — III. LLM Training & Fine Tuning | 104 / 150 | Renforcement par retours humains |
| taught_in | `concept:rlhf` → `chapter:llm.7.b` | Large Language Models — III. LLM Training & Fine Tuning | 104 / 150 | Renforcement par retours humains |
| uses | `concept:rlhf` → `concept:politique-rl` | Large Language Models — III. LLM Training & Fine Tuning | 104 / 150 | L’ajustement par renforcement porte sur la politique qui sélectionne les tokens  |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:rlhf` | Large Language Models — III. LLM Training & Fine Tuning | 105 / 150 | Renforcement par retours humains |
| taught_in | `concept:rlhf` → `chapter:llm.7.b` | Large Language Models — III. LLM Training & Fine Tuning | 105 / 150 | Renforcement par retours humains |
| uses | `concept:rlhf` → `concept:politique-rl` | Large Language Models — III. LLM Training & Fine Tuning | 105 / 150 | L’ajustement par renforcement porte sur la politique qui sélectionne les tokens  |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:distillation` | Large Language Models — III. LLM Training & Fine Tuning | 141 / 150 | Distillation de modèle |
| taught_in | `concept:distillation` → `chapter:llm.8.b` | Large Language Models — III. LLM Training & Fine Tuning | 141 / 150 | Distillation de modèle |
| covers | `document:course.llm.course-3-llms-with-lora-and-qlora-1` → `concept:distillation` | Large Language Models — III. LLM Training & Fine Tuning | 142 / 150 | Distillation de modèle |
| taught_in | `concept:distillation` → `chapter:llm.8.b` | Large Language Models — III. LLM Training & Fine Tuning | 142 / 150 | Distillation de modèle |
| covers | `document:course.llm.ch-0-ai-26-27-intro-essai` → `concept:resume-automatique` | L’intelligence artificielle… avec intelligence ! | 27 / 40 | Résumé automatique |
| taught_in | `concept:resume-automatique` → `chapter:ai-nlp.1` | L’intelligence artificielle… avec intelligence ! | 27 / 40 | Résumé automatique |
| covers | `document:course.llm.ch-0-ai-26-27-intro-essai` → `concept:intention-utilisateur` | L’intelligence artificielle… avec intelligence ! | 29 / 40 | Détection d’intention |
| covers | `document:course.llm.ch-0-ai-26-27-intro-essai` → `concept:resume-automatique` | L’intelligence artificielle… avec intelligence ! | 29 / 40 | Résumé automatique |
| taught_in | `concept:intention-utilisateur` → `chapter:ai-nlp.1` | L’intelligence artificielle… avec intelligence ! | 29 / 40 | Détection d’intention |
| taught_in | `concept:resume-automatique` → `chapter:ai-nlp.1` | L’intelligence artificielle… avec intelligence ! | 29 / 40 | Résumé automatique |
| covers | `document:article.data-mining.sipes-miningdata-2006` → `concept:extraction-information` | MINING FOR DATA | 3 / 6 | L’article explique comment repérer et recueillir des données grâce à la structur |
| covers | `document:article.data-mining.sipes-miningdata-2006` → `concept:extraction-information` | MINING FOR DATA | 4 / 6 | L’article explique comment repérer et recueillir des données grâce à la structur |
| covers | `document:article.ml-dl.machine-learning-assisted-conv` → `concept:apprentissage-supervise` | Machine Learning Assisted Conv | 141 / 160 | Le facteur de correction sert de cible à des modèles entraînés puis évalués sur  |
| covers | `document:course.ml-dl.machine-learning-cheatsheet-rl-dt-rf` → `concept:boosting-gradient` | Machine Learning Cheatsheet | 5 / 5 | Ensembles construits séquentiellement |
| covers | `document:article.ml-dl.machine-learning-for-multi-acc` → `concept:reseau-de-neurones` | Machine Learning for Multi-Acc | 96 / 116 | Le réseau profond apprend à sélectionner un modèle de prévision de la consommati |
| covers | `document:article.ml-dl.machine-learning-in-data-drive` → `concept:boosting-gradient` | Machine Learning in Data-Drive | 59 / 173 | Le classifieur XGBoost prédit la disparition de liaisons du réseau de transport. |
| covers | `document:article.ml-dl.mullainathan-machinelearningapplied-2017` → `concept:apprentissage-supervise` | Machine Learning: An Applied Econometric Approach | 3 / 21 | Apprentissage supervisé et production de prédictions |
| covers | `document:article.ml-dl.liu-machinelearningalgorithms-2019` → `concept:visualisation-multivariee` | Machine-Learning Algorithms | 3 / 4 | L’article décrit l’emploi de nuages de points pour comparer les signatures spect |
| covers | `document:article.llm.memory-efficient-llm-inference` → `concept:cache-kv` | Memory-Efficient LLM Inference Algorithms | 40 / 188 | Stockage des états des tokens déjà traités |
| covers | `document:article.llm.memory-efficient-llm-inference` → `concept:quantification-poids` | Memory-Efficient LLM Inference Algorithms | 59 / 188 | Compression de poids et traitement des valeurs atypiques |
| covers | `document:article.llm.memory-efficient-llm-inference` → `concept:quantification-poids` | Memory-Efficient LLM Inference Algorithms | 60 / 188 | Compression de poids et traitement des valeurs atypiques |
| covers | `document:article.data-mining.organization-module4-2019` → `concept:visualisation-multivariee` | Module 4 | 3 / 15 | Le module propose de cartographier les indicateurs par territoire et demande de  |
| covers | `document:article.data-mining.organization-module4-2019` → `concept:visualisation-multivariee` | Module 4 | 14 / 15 | Le module propose de cartographier les indicateurs par territoire et demande de  |
| covers | `document:article.data-mining.multivariate-decision-trees-fo` → `concept:discriminante-lineaire` | Multivariate decision trees fo | 7 / 155 | Analyse discriminante pour diviser un nœud |
| covers | `document:article.data-mining.multivariate-linear-and-nonlin` → `concept:arbre-de-classification` | Multivariate linear and nonlin | 3 / 116 | Nœuds de décision et feuilles de prédiction |
| covers | `document:book.ai-nlp.natural-language-processing-with-python-steven-bird-ewan-kle` → `concept:classification-texte` | Natural Language Processing with Python | 130 / 259 | Étiquetage et apprentissage de la classification |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:text-mining` | Natural Language Processing with Transformers | 45 / 409 | Classification de documents et recherche par pondération des termes |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:decodage-glouton` | Natural Language Processing with Transformers | 151 / 409 | Choix à chaque pas de génération |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:echantillonnage-token` | Natural Language Processing with Transformers | 158 / 409 | Échantillonnage et troncature des candidats |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:resume-automatique` | Natural Language Processing with Transformers | 165 / 409 | Introduction au résumé de documents |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:text-mining` | Natural Language Processing with Transformers | 209 / 409 | Classification de documents et recherche par pondération des termes |
| covers | `document:book.ai-nlp.natural-language-processing-with-transformers-building-lewis` → `concept:quantification-poids` | Natural Language Processing with Transformers | 254 / 409 | Accélération des calculs par quantification |
| covers | `document:article.llm.objective-approaches-in-a-subj` → `concept:resume-automatique` | Objective Approaches in a Subj | 3 / 397 | Résumé de notes cliniques |
| covers | `document:course.data-mining.pb-afd-6pts` → `concept:afd` | PB-AFD-6pts | 1 / 2 | Calcul de la projection discriminante sur six points |
| covers | `document:course.data-mining.pb-afd-6pts` → `concept:dispersion-inter-intra` | PB-AFD-6pts | 1 / 2 | Décomposition de la dispersion |
| covers | `document:course.data-mining.pb-afd-6pts` → `concept:afd` | PB-AFD-6pts | 2 / 2 | Calcul de la projection discriminante sur six points |
| covers | `document:course.data-mining.pb-afd-6pts` → `concept:dispersion-inter-intra` | PB-AFD-6pts | 2 / 2 | Décomposition de la dispersion |
| covers | `document:course.data-mining.pb-afd-6pts-sol` → `concept:add` | PB-AFD-6pts-sol | 1 / 3 | Affectation au moyen des scores projetés |
| covers | `document:course.data-mining.pb-afd-6pts-sol` → `concept:add` | PB-AFD-6pts-sol | 3 / 3 | Affectation au moyen des scores projetés |
| covers | `document:article.data-mining.pervasive-data-mining-engine` → `concept:matrice-de-confusion` | Pervasive Data Mining Engine | 33 / 91 | Les tableaux 1 et 2 comparent les classes observées et prédites, puis illustrent |
| covers | `document:article.data-mining.a-rough-sets-assisted-meta-lea` → `concept:arbre-de-classification` | ProQuest Dissertations | 47 / 88 | Recommandation de classifieurs selon les données |
| covers | `document:article.data-mining.a-rough-sets-assisted-meta-lea` → `concept:arbre-de-classification` | ProQuest Dissertations | 78 / 88 | Recommandation de classifieurs selon les données |
| covers | `document:article.analyse-donnees.caumont-quelquesproblmeslis-1989` → `concept:validation-partition` | Quelques problèmes liés à la validité d’une classification | 3 / 18 | Choix du nombre de classes et typologie optimale |
| covers | `document:article.analyse-donnees.caumont-quelquesproblmeslis-1989` → `concept:validation-partition` | Quelques problèmes liés à la validité d’une classification | 9 / 18 | Choix du nombre de classes et typologie optimale |
| covers | `document:article.analyse-donnees.caumont-quelquesproblmeslis-1989` → `concept:validation-partition` | Quelques problèmes liés à la validité d’une classification | 11 / 18 | Choix du nombre de classes et typologie optimale |
| covers | `document:course.ml-dl.rl-2` → `concept:monte-carlo-rl` | RL sans modèle (model-free) : Q-learning | 6 / 46 | Évaluation Monte-Carlo en RL |
| taught_in | `concept:monte-carlo-rl` → `chapter:ml-dl.6.a` | RL sans modèle (model-free) : Q-learning | 6 / 46 | Évaluation Monte-Carlo en RL |
| uses | `concept:monte-carlo-rl` → `concept:retour-actualise` | RL sans modèle (model-free) : Q-learning | 6 / 46 | Les mises à jour Monte-Carlo moyennent les retours observés en fin d’épisode. |
| covers | `document:course.ml-dl.rl-2` → `concept:monte-carlo-rl` | RL sans modèle (model-free) : Q-learning | 7 / 46 | Évaluation Monte-Carlo en RL |
| taught_in | `concept:monte-carlo-rl` → `chapter:ml-dl.6.a` | RL sans modèle (model-free) : Q-learning | 7 / 46 | Évaluation Monte-Carlo en RL |
| uses | `concept:monte-carlo-rl` → `concept:retour-actualise` | RL sans modèle (model-free) : Q-learning | 7 / 46 | Les mises à jour Monte-Carlo moyennent les retours observés en fin d’épisode. |
| covers | `document:course.ml-dl.rl-2` → `concept:epsilon-glouton` | RL sans modèle (model-free) : Q-learning | 12 / 46 | Politique ε-gloutonne |
| is_a | `concept:epsilon-glouton` → `concept:politique-rl` | RL sans modèle (model-free) : Q-learning | 12 / 46 | Un choix ε-glouton mélange exploitation de la politique et exploration aléatoire |
| taught_in | `concept:epsilon-glouton` → `chapter:ml-dl.6.b` | RL sans modèle (model-free) : Q-learning | 12 / 46 | Politique ε-gloutonne |
| covers | `document:course.ml-dl.rl-2` → `concept:epsilon-glouton` | RL sans modèle (model-free) : Q-learning | 13 / 46 | Politique ε-gloutonne |
| is_a | `concept:epsilon-glouton` → `concept:politique-rl` | RL sans modèle (model-free) : Q-learning | 13 / 46 | Un choix ε-glouton mélange exploitation de la politique et exploration aléatoire |
| taught_in | `concept:epsilon-glouton` → `chapter:ml-dl.6.b` | RL sans modèle (model-free) : Q-learning | 13 / 46 | Politique ε-gloutonne |
| covers | `document:exercises.data-mining.reg-logistique-exercice` → `concept:test-wald` | Reg-logistique-Exercice | 2 / 2 | Significativité d’un coefficient |
| uses | `concept:carte-caracteristiques` → `concept:convolution` | Réseaux de convolution | 22 / 40 | Chaque filtre appliqué à l’entrée produit une carte d’activations. |
| uses | `concept:convolution` → `concept:remplissage-convolution` | Réseaux de convolution | 38 / 40 | Le remplissage intervient dans le calcul de la taille de la sortie convolutionne |
| covers | `document:article.ml-dl.supervised-machine-learning-ap` → `concept:apprentissage-supervise` | Supervised Machine Learning Ap | 4 / 224 | Apprentissage pour la prédiction en phylogénétique |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:svr` | Support Vector Machines with Applications | 2 / 16 | Extension de la méthode à la régression |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:astuce-du-noyau` | Support Vector Machines with Applications | 3 / 16 | Projection et calcul implicite dans l’espace de caractéristiques |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:astuce-du-noyau` | Support Vector Machines with Applications | 5 / 16 | Projection et calcul implicite dans l’espace de caractéristiques |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:marge-souple` | Support Vector Machines with Applications | 6 / 16 | Régularisation et marge non séparable |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:marge-souple` | Support Vector Machines with Applications | 7 / 16 | Régularisation et marge non séparable |
| covers | `document:article.data-mining.moguerza-supportvectormachines-2006` → `concept:marge-souple` | Support Vector Machines with Applications | 8 / 16 | Régularisation et marge non séparable |
| covers | `document:exercises.ml-dl.td-correction` → `concept:logique-predicats` | TD + Correction | 1 / 3 | Logique des prédicats |
| taught_in | `concept:logique-predicats` → `chapter:ai-nlp.1` | TD + Correction | 1 / 3 | Logique des prédicats |
| covers | `document:exercises.ml-dl.td-correction` → `concept:logique-predicats` | TD + Correction | 2 / 3 | Logique des prédicats |
| taught_in | `concept:logique-predicats` → `chapter:ai-nlp.1` | TD + Correction | 2 / 3 | Logique des prédicats |
| covers | `document:exercises.analyse-donnees.td-1` → `concept:centre-de-gravite` | TD 1 | 1 / 2 | Centrage des dix points |
| covers | `document:exercises.analyse-donnees.td-1` → `concept:valeurs-propres` | TD 1 | 2 / 2 | Calcul par axe factoriel |
| covers | `document:exercises.analyse-donnees.td-1-corrige` → `concept:acp` | TD 1 Corrigé | 1 / 5 | Calcul manuel et avec R |
| covers | `document:exercises.analyse-donnees.td-1-corrige` → `concept:acp` | TD 1 Corrigé | 2 / 5 | Calcul manuel et avec R |
| covers | `document:exercises.analyse-donnees.td-1-corrige` → `concept:contributions-cos2` | TD 1 Corrigé | 2 / 5 | Tableau des contributions |
| covers | `document:exercises.analyse-donnees.td-1-corrige` → `concept:contributions-cos2` | TD 1 Corrigé | 3 / 5 | Tableau des contributions |
| covers | `document:exercises.analyse-donnees.tp-4` → `concept:validation-partition` | TP 4 | 2 / 3 | Sélection du nombre de classes |
| covers | `document:exercises.analyse-donnees.tp-4` → `concept:validation-partition` | TP 4 | 3 / 3 | Sélection du nombre de classes |
| covers | `document:exercises.ml-dl.tp-0-dl` → `concept:reseau-de-neurones` | TP-0-DL | 1 / 4 | Réseau Keras sur MNIST |
| covers | `document:exercises.ml-dl.tp-0-dl` → `concept:reseau-de-neurones` | TP-0-DL | 2 / 4 | Réseau Keras sur MNIST |
| covers | `document:exercises.ml-dl.tp-0-dl` → `concept:reseau-de-neurones` | TP-0-DL | 3 / 4 | Réseau Keras sur MNIST |
| covers | `document:article.llm.genre-prediction-using-rnns-an` → `concept:classification-texte` | Thesis: University Format | 2 / 26 | Prédiction d’un genre par un modèle récurrent |
| covers | `document:article.llm.genre-prediction-using-rnns-an` → `concept:classification-texte` | Thesis: University Format | 7 / 26 | Prédiction d’un genre par un modèle récurrent |
| covers | `document:article.ml-dl.towards-deep-learning-system-a` → `concept:hyperparametre` | Towards Deep Learning System a | 187 / 276 | Le chapitre 8 examine l’effet de réglages tels que la taille des mini-lots sur l |
| covers | `document:article.data-mining.unsupervised-random-forests-an` → `concept:apprentissage-non-supervise` | Unsupervised Random Forests an | 5 / 125 | Regroupement par transformations des caractéristiques |
| covers | `document:article.llm.wu-automationllm-2024` → `concept:classification-texte` | Wu-AutomationLLM-2024 | 2 / 4 | Évaluation de la classification de commentaires |
| covers | `document:article.llm.wu-automationllm-2024` → `concept:classification-texte` | Wu-AutomationLLM-2024 | 3 / 4 | Évaluation de la classification de commentaires |
| covers | `document:article.llm.wu-automationllm-2024` → `concept:sft` | Wu-AutomationLLM-2024 | 3 / 4 | Affinage de la tête et du modèle sur les catégories |
| covers | `document:article.llm.wu-automationllm-2024` → `concept:classification-texte` | Wu-AutomationLLM-2024 | 4 / 4 | Évaluation de la classification de commentaires |
| covers | `document:article.ml-dl.fairtrace-an-automated-unsup` → `concept:boosting-gradient` | YelshettyNeha_Spring2024 | 35 / 74 | Les auteurs entraînent LightGBM sur des données simulées pour prédire la sévérit |
| covers | `document:article.ml-dl.fairtrace-an-automated-unsup` → `concept:boosting-gradient` | YelshettyNeha_Spring2024 | 36 / 74 | Les auteurs entraînent LightGBM sur des données simulées pour prédire la sévérit |
| part_of | `chapter:analyse-donnees.5.d` → `chapter:analyse-donnees.5` | Analyse des correspondances multiples | 14 / 23 | 5.d Interprétation des résultats de l’ACM |
| part_of | `chapter:analyse-donnees.5.e` → `chapter:analyse-donnees.5` | Analyse des correspondances multiples | 19 / 23 | 5.e Étude des données canines |
| part_of | `chapter:analyse-donnees.4.e` → `chapter:analyse-donnees.4` | Analyse factorielle des correspondances | 28 / 33 | 4.e Exemple d’application de l’AFC |
| part_of | `chapter:data-mining.3.d` → `chapter:data-mining.3` | Analyse factorielle discriminante | 43 / 47 | 3.d Analyse discriminante bayésienne gaussienne |
| part_of | `chapter:data-mining.5.c` → `chapter:data-mining.5` | Arbres de décision | 47 / 60 | 5.c Arbres sous R avec rpart |
| part_of | `chapter:ml-dl.4` → `subject:ml-dl` | Architectures de CNN et classification d’images | 1 / 43 | 4. Architectures CNN et transfert |
| part_of | `chapter:ml-dl.4.c` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 3 / 43 | 4.c Transfert d’apprentissage |
| part_of | `chapter:ml-dl.4.a` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 4 / 43 | 4.a Architectures de classification d’images |
| part_of | `chapter:ml-dl.4.a` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 8 / 43 | 4.a Architectures de classification d’images |
| part_of | `chapter:ml-dl.4.a` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 11 / 43 | 4.a Architectures de classification d’images |
| part_of | `chapter:ml-dl.4.b` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 23 / 43 | 4.b Inception et réseaux résiduels |
| part_of | `chapter:ml-dl.4.b` → `chapter:ml-dl.4` | Architectures de CNN et classification d’images | 31 / 43 | 4.b Inception et réseaux résiduels |
| part_of | `chapter:analyse-donnees.6.g` → `chapter:analyse-donnees.6` | Classification automatique | 33 / 81 | 6.g Classification sur données qualitatives et mixtes |
| part_of | `chapter:analyse-donnees.6.i` → `chapter:analyse-donnees.6` | Classification automatique | 62 / 81 | 6.i Modèles de mélange et algorithme EM |
| part_of | `chapter:ml-dl.7` → `subject:ml-dl` | Deep reinforcement learning : algorithmes acteur-critique | 1 / 37 | 7. Gradient de politique et acteur-critique |
| part_of | `chapter:ml-dl.7.a` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 7 / 37 | 7.a REINFORCE et estimation de l’avantage |
| part_of | `chapter:ml-dl.7.a` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 10 / 37 | 7.a REINFORCE et estimation de l’avantage |
| part_of | `chapter:ml-dl.7.b` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 13 / 37 | 7.b A2C et PPO |
| part_of | `chapter:ml-dl.7.b` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 17 / 37 | 7.b A2C et PPO |
| part_of | `chapter:ml-dl.7.c` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 26 / 37 | 7.c Expériences sur CartPole |
| part_of | `chapter:ml-dl.7.c` → `chapter:ml-dl.7` | Deep reinforcement learning : algorithmes acteur-critique | 29 / 37 | 7.c Expériences sur CartPole |
| part_of | `chapter:ml-dl.2` → `subject:ml-dl` | Entraînement des réseaux profonds | 1 / 26 | 2. Entraînement des réseaux profonds |
| part_of | `chapter:ml-dl.2.a` → `chapter:ml-dl.2` | Entraînement des réseaux profonds | 4 / 26 | 2.a Optimiseurs adaptatifs et momentum |
| part_of | `chapter:ml-dl.2.b` → `chapter:ml-dl.2` | Entraînement des réseaux profonds | 10 / 26 | 2.b Régularisation et surapprentissage |
| part_of | `chapter:ml-dl.2.c` → `chapter:ml-dl.2` | Entraînement des réseaux profonds | 18 / 26 | 2.c Initialisation et normalisation |
| part_of | `chapter:ml-dl.2.c` → `chapter:ml-dl.2` | Entraînement des réseaux profonds | 20 / 26 | 2.c Initialisation et normalisation |
| part_of | `chapter:ml-dl.1` → `subject:ml-dl` | Introduction au Deep Learning | 1 / 52 | 1. Bases des réseaux de neurones |
| part_of | `chapter:ml-dl.1.a` → `chapter:ml-dl.1` | Introduction au Deep Learning | 5 / 52 | 1.a Perceptron et descente de gradient |
| part_of | `chapter:ml-dl.1.b` → `chapter:ml-dl.1` | Introduction au Deep Learning | 13 / 52 | 1.b Régression logistique et rétropropagation |
| part_of | `chapter:ml-dl.1.c` → `chapter:ml-dl.1` | Introduction au Deep Learning | 21 / 52 | 1.c Activations et fonctions de perte |
| part_of | `chapter:ml-dl.1.c` → `chapter:ml-dl.1` | Introduction au Deep Learning | 32 / 52 | 1.c Activations et fonctions de perte |
| part_of | `chapter:ml-dl.1.d` → `chapter:ml-dl.1` | Introduction au Deep Learning | 41 / 52 | 1.d Descente de gradient stochastique et mini-lots |
| part_of | `chapter:ml-dl.1.d` → `chapter:ml-dl.1` | Introduction au Deep Learning | 43 / 52 | 1.d Descente de gradient stochastique et mini-lots |
| part_of | `chapter:ml-dl.1.e` → `chapter:ml-dl.1` | Introduction au Deep Learning | 47 / 52 | 1.e Classification de chiffres manuscrits |
| part_of | `chapter:ml-dl.5` → `subject:ml-dl` | Introduction au reinforcement learning | 1 / 52 | 5. Fondements de l’apprentissage par renforcement |
| part_of | `chapter:ml-dl.5.a` → `chapter:ml-dl.5` | Introduction au reinforcement learning | 8 / 52 | 5.a Agent, récompense et politique |
| part_of | `chapter:ml-dl.5.a` → `chapter:ml-dl.5` | Introduction au reinforcement learning | 9 / 52 | 5.a Agent, récompense et politique |
| part_of | `chapter:ml-dl.5.a` → `chapter:ml-dl.5` | Introduction au reinforcement learning | 17 / 52 | 5.a Agent, récompense et politique |
| part_of | `chapter:ml-dl.5.c` → `chapter:ml-dl.5` | Introduction au reinforcement learning | 35 / 52 | 5.c Fonctions de valeur et optimalité |
| part_of | `chapter:ml-dl.5.c` → `chapter:ml-dl.5` | Introduction au reinforcement learning | 37 / 52 | 5.c Fonctions de valeur et optimalité |
| part_of | `chapter:llm.1` → `subject:llm` | Large Language Models — I. Transformers | 1 / 100 | 1. Des tokens au Transformer |
| part_of | `chapter:ai-nlp.1.a` → `chapter:ai-nlp.1` | Large Language Models — I. Transformers | 3 / 100 | 1.a Tâches spécialisées du NLP |
| part_of | `chapter:ai-nlp.2` → `subject:ai-nlp` | Large Language Models — I. Transformers | 9 / 100 | 2. Tokenisation |
| part_of | `chapter:ai-nlp.2.a` → `chapter:ai-nlp.2` | Large Language Models — I. Transformers | 10 / 100 | 2.a Mots, caractères et sous-mots |
| part_of | `chapter:ai-nlp.2.a` → `chapter:ai-nlp.2` | Large Language Models — I. Transformers | 11 / 100 | 2.a Mots, caractères et sous-mots |
| part_of | `chapter:ai-nlp.2.a` → `chapter:ai-nlp.2` | Large Language Models — I. Transformers | 12 / 100 | 2.a Mots, caractères et sous-mots |
| part_of | `chapter:ai-nlp.2.b` → `chapter:ai-nlp.2` | Large Language Models — I. Transformers | 13 / 100 | 2.b Tokens spéciaux |
| part_of | `chapter:ai-nlp.3` → `subject:ai-nlp` | Large Language Models — I. Transformers | 18 / 100 | 3. Représentations vectorielles |
| part_of | `chapter:ai-nlp.3.a` → `chapter:ai-nlp.3` | Large Language Models — I. Transformers | 18 / 100 | 3.a Encodage one-hot et embeddings |
| part_of | `chapter:llm.1.a` → `chapter:llm.1` | Large Language Models — I. Transformers | 18 / 100 | 1.a Attention et représentations de tokens |
| part_of | `chapter:ai-nlp.4` → `subject:ai-nlp` | Large Language Models — I. Transformers | 30 / 100 | 4. Modélisation séquentielle |
| part_of | `chapter:ai-nlp.4.a` → `chapter:ai-nlp.4` | Large Language Models — I. Transformers | 30 / 100 | 4.a Réseaux récurrents et classification |
| part_of | `chapter:ai-nlp.4.a` → `chapter:ai-nlp.4` | Large Language Models — I. Transformers | 36 / 100 | 4.a Réseaux récurrents et classification |
| part_of | `chapter:ai-nlp.4.b` → `chapter:ai-nlp.4` | Large Language Models — I. Transformers | 39 / 100 | 4.b Attention et dépendances longues |
| part_of | `chapter:llm.1.a` → `chapter:llm.1` | Large Language Models — I. Transformers | 43 / 100 | 1.a Attention et représentations de tokens |
| part_of | `chapter:ai-nlp.5` → `subject:ai-nlp` | Large Language Models — I. Transformers | 49 / 100 | 5. Traduction et modèles à attention |
| part_of | `chapter:llm.1.b` → `chapter:llm.1` | Large Language Models — I. Transformers | 49 / 100 | 1.b Couches du Transformer |
| part_of | `chapter:ai-nlp.5.a` → `chapter:ai-nlp.5` | Large Language Models — I. Transformers | 50 / 100 | 5.a Architecture encodeur-décodeur |
| part_of | `chapter:llm.1.b` → `chapter:llm.1` | Large Language Models — I. Transformers | 54 / 100 | 1.b Couches du Transformer |
| part_of | `chapter:ai-nlp.5.b` → `chapter:ai-nlp.5` | Large Language Models — I. Transformers | 55 / 100 | 5.b Décodeur et attention croisée |
| part_of | `chapter:ai-nlp.5.b` → `chapter:ai-nlp.5` | Large Language Models — I. Transformers | 56 / 100 | 5.b Décodeur et attention croisée |
| part_of | `chapter:llm.1.b` → `chapter:llm.1` | Large Language Models — I. Transformers | 56 / 100 | 1.b Couches du Transformer |
| part_of | `chapter:llm.2` → `subject:llm` | Large Language Models — II. Large Language Models | 2 / 135 | 2. Familles de modèles et lois d’échelle |
| part_of | `chapter:ai-nlp.5.c` → `chapter:ai-nlp.5` | Large Language Models — II. Large Language Models | 4 / 135 | 5.c Encodeurs bidirectionnels et tâches aval |
| part_of | `chapter:llm.2.a` → `chapter:llm.2` | Large Language Models — II. Large Language Models | 4 / 135 | 2.a Modèles encodeurs et décodeurs |
| part_of | `chapter:ai-nlp.5.c` → `chapter:ai-nlp.5` | Large Language Models — II. Large Language Models | 5 / 135 | 5.c Encodeurs bidirectionnels et tâches aval |
| part_of | `chapter:llm.2.a` → `chapter:llm.2` | Large Language Models — II. Large Language Models | 15 / 135 | 2.a Modèles encodeurs et décodeurs |
| part_of | `chapter:llm.2.b` → `chapter:llm.2` | Large Language Models — II. Large Language Models | 20 / 135 | 2.b Dimensionnement et coût d’entraînement |
| part_of | `chapter:llm.3` → `subject:llm` | Large Language Models — II. Large Language Models | 32 / 135 | 3. Variantes d’architecture |
| part_of | `chapter:llm.3.a` → `chapter:llm.3` | Large Language Models — II. Large Language Models | 39 / 135 | 3.a Mélanges d’experts |
| part_of | `chapter:llm.3.b` → `chapter:llm.3` | Large Language Models — II. Large Language Models | 49 / 135 | 3.b Positions, attention et normalisation |
| part_of | `chapter:llm.3.b` → `chapter:llm.3` | Large Language Models — II. Large Language Models | 72 / 135 | 3.b Positions, attention et normalisation |
| part_of | `chapter:llm.3.b` → `chapter:llm.3` | Large Language Models — II. Large Language Models | 83 / 135 | 3.b Positions, attention et normalisation |
| part_of | `chapter:llm.4` → `subject:llm` | Large Language Models — II. Large Language Models | 87 / 135 | 4. Génération et contexte |
| part_of | `chapter:llm.4.a` → `chapter:llm.4` | Large Language Models — II. Large Language Models | 94 / 135 | 4.a Stratégies de décodage |
| part_of | `chapter:llm.4.a` → `chapter:llm.4` | Large Language Models — II. Large Language Models | 103 / 135 | 4.a Stratégies de décodage |
| part_of | `chapter:llm.4.b` → `chapter:llm.4` | Large Language Models — II. Large Language Models | 122 / 135 | 4.b Fenêtre de contexte et apprentissage en contexte |
| part_of | `chapter:llm.4.b` → `chapter:llm.4` | Large Language Models — II. Large Language Models | 130 / 135 | 4.b Fenêtre de contexte et apprentissage en contexte |
| part_of | `chapter:llm.5` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 5 / 150 | 5. Préentraînement et adaptation supervisée |
| part_of | `chapter:llm.5.a` → `chapter:llm.5` | Large Language Models — III. LLM Training & Fine Tuning | 7 / 150 | 5.a Prédiction du prochain token et teacher forcing |
| part_of | `chapter:llm.5.a` → `chapter:llm.5` | Large Language Models — III. LLM Training & Fine Tuning | 14 / 150 | 5.a Prédiction du prochain token et teacher forcing |
| part_of | `chapter:llm.5.b` → `chapter:llm.5` | Large Language Models — III. LLM Training & Fine Tuning | 36 / 150 | 5.b Affinage supervisé et suivi d’instructions |
| part_of | `chapter:llm.5.b` → `chapter:llm.5` | Large Language Models — III. LLM Training & Fine Tuning | 40 / 150 | 5.b Affinage supervisé et suivi d’instructions |
| part_of | `chapter:llm.6` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 48 / 150 | 6. Affinage économe en paramètres |
| part_of | `chapter:llm.6.a` → `chapter:llm.6` | Large Language Models — III. LLM Training & Fine Tuning | 48 / 150 | 6.a PEFT et LoRA |
| part_of | `chapter:llm.6.a` → `chapter:llm.6` | Large Language Models — III. LLM Training & Fine Tuning | 49 / 150 | 6.a PEFT et LoRA |
| part_of | `chapter:llm.6.b` → `chapter:llm.6` | Large Language Models — III. LLM Training & Fine Tuning | 61 / 150 | 6.b Quantification et QLoRA |
| part_of | `chapter:llm.6.b` → `chapter:llm.6` | Large Language Models — III. LLM Training & Fine Tuning | 70 / 150 | 6.b Quantification et QLoRA |
| part_of | `chapter:llm.7` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 82 / 150 | 7. Alignement sur les préférences |
| part_of | `chapter:llm.7.a` → `chapter:llm.7` | Large Language Models — III. LLM Training & Fine Tuning | 88 / 150 | 7.a Préférences et modèle de récompense |
| part_of | `chapter:llm.7.b` → `chapter:llm.7` | Large Language Models — III. LLM Training & Fine Tuning | 95 / 150 | 7.b RLHF et DPO |
| part_of | `chapter:llm.7.a` → `chapter:llm.7` | Large Language Models — III. LLM Training & Fine Tuning | 96 / 150 | 7.a Préférences et modèle de récompense |
| part_of | `chapter:llm.7.b` → `chapter:llm.7` | Large Language Models — III. LLM Training & Fine Tuning | 110 / 150 | 7.b RLHF et DPO |
| part_of | `chapter:llm.8` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 115 / 150 | 8. Raisonnement, distillation et recherche |
| part_of | `chapter:llm.8.a` → `chapter:llm.8` | Large Language Models — III. LLM Training & Fine Tuning | 116 / 150 | 8.a Raisonnement et GRPO |
| part_of | `chapter:llm.8.a` → `chapter:llm.8` | Large Language Models — III. LLM Training & Fine Tuning | 133 / 150 | 8.a Raisonnement et GRPO |
| part_of | `chapter:llm.8` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 144 / 150 | 8. Raisonnement, distillation et recherche |
| part_of | `chapter:llm.8.b` → `chapter:llm.8` | Large Language Models — III. LLM Training & Fine Tuning | 144 / 150 | 8.b Distillation et RAG |
| part_of | `chapter:llm.8` → `subject:llm` | Large Language Models — III. LLM Training & Fine Tuning | 148 / 150 | 8. Raisonnement, distillation et recherche |
| part_of | `chapter:llm.8.b` → `chapter:llm.8` | Large Language Models — III. LLM Training & Fine Tuning | 148 / 150 | 8.b Distillation et RAG |
| part_of | `chapter:ai-nlp.1` → `subject:ai-nlp` | L’intelligence artificielle… avec intelligence ! | 30 / 40 | 1. Usages du traitement automatique des langues |
| part_of | `chapter:ml-dl.6` → `subject:ml-dl` | RL sans modèle (model-free) : Q-learning | 1 / 46 | 6. Apprentissage par renforcement sans modèle |
| part_of | `chapter:ml-dl.6.a` → `chapter:ml-dl.6` | RL sans modèle (model-free) : Q-learning | 6 / 46 | 6.a Monte-Carlo et différences temporelles |
| part_of | `chapter:ml-dl.6.a` → `chapter:ml-dl.6` | RL sans modèle (model-free) : Q-learning | 9 / 46 | 6.a Monte-Carlo et différences temporelles |
| part_of | `chapter:ml-dl.6.b` → `chapter:ml-dl.6` | RL sans modèle (model-free) : Q-learning | 12 / 46 | 6.b Exploration, SARSA et Q-learning |
| part_of | `chapter:ml-dl.6.b` → `chapter:ml-dl.6` | RL sans modèle (model-free) : Q-learning | 15 / 46 | 6.b Exploration, SARSA et Q-learning |
| part_of | `chapter:ml-dl.6.b` → `chapter:ml-dl.6` | RL sans modèle (model-free) : Q-learning | 19 / 46 | 6.b Exploration, SARSA et Q-learning |
| part_of | `chapter:ml-dl.3` → `subject:ml-dl` | Réseaux de convolution | 1 / 40 | 3. Réseaux convolutifs |
| part_of | `chapter:ml-dl.3.a` → `chapter:ml-dl.3` | Réseaux de convolution | 10 / 40 | 3.a Convolution et cartes de caractéristiques |
| part_of | `chapter:ml-dl.3.a` → `chapter:ml-dl.3` | Réseaux de convolution | 20 / 40 | 3.a Convolution et cartes de caractéristiques |
| part_of | `chapter:ml-dl.3.b` → `chapter:ml-dl.3` | Réseaux de convolution | 25 / 40 | 3.b Pas, remplissage et pooling |
| part_of | `chapter:ml-dl.3.b` → `chapter:ml-dl.3` | Réseaux de convolution | 26 / 40 | 3.b Pas, remplissage et pooling |
| part_of | `chapter:ml-dl.3.b` → `chapter:ml-dl.3` | Réseaux de convolution | 29 / 40 | 3.b Pas, remplissage et pooling |
| part_of | `chapter:ml-dl.3.c` → `chapter:ml-dl.3` | Réseaux de convolution | 36 / 40 | 3.c Couches de classification et dimensions |
