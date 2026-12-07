# Évaluation de la justesse (7 décembre 2026)

Graphe « 7-final » (celui servi le 7 décembre au matin), index de 26 788 passages, modèle de réponse
gpt-oss-32k. Seul le **volet recherche** a été lancé ; le volet réponses viendra après le contrôle du
nouveau graphe. Résultats bruts : `eval/resultats/recherche-20261207-0703.{json,md}`.

## Méthode

**Questions** (`eval/questions.jsonl`, 30 questions, toutes écrites pour cette évaluation) :

- 20 questions sur des concepts dont les pages de preuve passent le contrôle strict
  (`data/controle-pages.json` : libellé ou alias sur la page ou une voisine), 4 par matière, 10 avec le
  nom du concept et 10 reformulées sans lui. Analyse des données, Data Mining, ML/DL : concepts
  admissibles de la démo (au moins 2 pages de preuve, toutes contrôlées, aucune venant des 3 diaporamas
  LLM en images). IA (NLP) et LLM n'ont que 2 et 0 concepts admissibles : pour ces deux matières, les
  preuves venant des 3 diaporamas sont ignorées et toutes les autres doivent passer le contrôle ;
- les 6 questions de DEMO.md ;
- 4 questions hors du corpus (consensus Raft, iptables, photosynthèse, couscous ; aucun de ces mots
  n'apparaît dans l'index).

**Pages attendues** : les pages citées en preuve par le graphe (relations covers et taught_in) pour les
concepts de la question, hors des 3 diaporamas ; pour la question sur l'article, ses pages citées en
preuve. Une page est bonne à une page près.

**Volet recherche** (`scripts/evaluer.py --volet recherche`, sans modèle de réponse) : pour chaque
question, les 6 passages retenus par l'appli avec les vecteurs seuls, puis en hybride (mots-clés BM25
et vecteurs fusionnés par rang réciproque). Deux variantes :

- **chaîne complète** : comme l'appli, les pages citées par le graphe d'abord (4 au plus), puis la
  recherche ;
- **recherche seule** : sans ces pages, pour isoler l'effet des mots-clés.

On mesure le nombre de questions touchées (au moins un passage d'une page attendue) et le rang moyen
(1 à 6) du premier bon passage. Les 4 questions hors corpus sont exclues de ces deux mesures.

## Chiffres

| | Vecteurs seuls | Hybride |
|---|---|---|
| Chaîne complète : questions touchées | 23/26 | 23/26 |
| Chaîne complète : rang moyen de la 1re bonne page | 1,83 | 1,87 |
| Recherche seule : questions touchées | 19/26 | 17/26 |
| Recherche seule : rang moyen de la 1re bonne page | 1,53 | 1,24 |

Par type (touchées, rang moyen) :

| Type | Complète, vecteurs | Complète, hybride | Seule, vecteurs | Seule, hybride |
|---|---|---|---|---|
| concept nommé (10) | 10 (1,5) | 10 (1,5) | 9 (1,89) | 8 (1,38) |
| concept reformulé (10) | 7 (3) | 7 (3,14) | 5 (1) | 5 (1,2) |
| DEMO.md (6) | 6 (1) | 6 (1) | 5 (1,4) | 4 (1) |

Lecture :

- **Dans l'appli (chaîne complète), l'hybride ne change presque rien** : mêmes 23 questions touchées ; une
  seule question change de rang (C16, de 5 à 6). Les pages citées par le graphe occupent la plupart des
  places, et la fusion ne joue que sur les 2 dernières.
- **Seule, la recherche hybride place mieux la première bonne page** (1,24 au lieu de 1,53) mais touche
  deux questions de moins :
  - D4 (rapport de cotes) : l'hybride retient des pages justes du cours de régression logistique (p. 34,
    « interprétation des coefficients »), mais à deux pages de la page de preuve (p. 36) : perte due à
    la mesure plus qu'à la recherche ;
  - C17 (grand modèle de langage) : vraie perte. La question est en français, les articles sur les LLM
    en anglais ; les mots-clés « modèle » et « grand » ramènent des pages françaises hors sujet (cours
    sur les arbres). Les vecteurs, eux, passent d'une langue à l'autre.
- Le gain attendu de l'hybride, les termes rares, n'est pas représenté dans ces 30 questions. Les tests
  le montrent à part : « Qu'est-ce qu'un DDQN ? » et « À quoi sert un GMM ? » passent de 0 à 2 passages
  contenant le sigle.

## Les 10 pires cas (chaîne complète, hybride)

| Id | Rang | Question | Cause probable |
|---|---|---|---|
| C08 | aucun | Quel classifieur cherche la frontière linéaire la plus éloignée des points les plus proches des deux classes ? | SVM est bien un concept de départ, mais les places des pages du graphe vont aux cours des autres concepts de départ (hyperplan séparateur, perceptron) |
| C12 | aucun | Pourquoi les premières couches d'un réseau très profond apprennent-elles parfois à peine ? | concept trouvé ; une seule page attendue, évincée par les pages des autres concepts (réseaux de neurones, réseau résiduel) |
| C19 | aucun | Quel modèle génère du texte de gauche à droite en n'utilisant que la partie décodeur du Transformer ? | concept trouvé en 3e ; ses 2 pages attendues (un livre) passent après les cours des autres concepts |
| C16 | 6 | Comment découper un mot rare en morceaux plus fréquents avant de le donner à un modèle de langue ? | seul cas où le concept (tokenisation en sous-mots) n'est pas trouvé ; la page vient de la recherche |
| C15 | 5 | Comment un décodeur peut-il garder plusieurs hypothèses de phrase à chaque étape… ? | recherche en faisceau trouvée en 3e, après le décodage glouton |
| C11 | 4 | Pourquoi un agent qui apprend avec un réseau de neurones conserve-t-il ses transitions passées… ? | rejeu d'expériences trouvé en 4e concept de départ |
| C18 | 4 | Pourquoi utiliser une attention multi-têtes plutôt qu'une seule attention ? | pages d'attention causale et croisée d'abord |
| C20 | 4 | Quelle architecture de traduction remplace entièrement la récurrence par des mécanismes d'attention ? | pages des autres concepts d'attention d'abord |
| C13 | 2 | Qu'est-ce que la reconnaissance d'entités nommées ? | une page voisine d'abord |
| C17 | 2 | Qu'est-ce qu'un grand modèle de langage ? | idem |

Constat commun aux trois échecs : le concept visé est trouvé, mais l'étape 1 donne les 4 places à des
pages de cours d'autres concepts de départ, car les cours passent avant les livres et les articles,
quel que soit le concept. Une piste, hors de cette tâche : réserver au moins une page de preuve au
concept le plus proche de la question.

## Limites

- **Questions écrites par moi**, à partir des descriptions du graphe : vocabulaire proche de celui du
  graphe, pas de questions d'étudiants réelles ; 30 questions seulement, donc un écart de 1 ou 2
  questions n'est pas significatif.
- **Pages attendues = preuves du graphe** : une bonne page que le graphe ne cite pas compte comme une
  erreur (cas de D4). La mesure favorise la chaîne complète, qui lit justement ces pages en premier.
- **Pas de questions sur des termes rares**, là où les mots-clés aident le plus.
- **Volet réponses non lancé** : le juge (gemma4-16k) n'a encore rien noté ; ses verdicts devront être
  relus à la main sur un échantillon, un juge automatique pouvant se tromper dans les deux sens.

## Volet réponses

À lancer après le contrôle du nouveau graphe : `.venv/bin/python scripts/evaluer.py --volet reponses`
(environ 30 réponses de gpt-oss, puis le juge gemma4-16k, puis gpt-oss rechargé par /api/prechauffer ;
rien n'est écrit dans le cache ni le journal de la démo). Avec le nouveau graphe, régénérer d'abord les pages
attendues : `.venv/bin/python eval/construire_questions.py` (mêmes questions, preuves du graphe actif).
