# Démonstration d'ESSAI Research Studio (7 décembre 2026, 5 minutes)

> **Vérification du matin** (sur la tour, ou depuis le Mac par `ssh tour '…'`), dans cet ordre :
>
> ```bash
> ~/studio/scripts/verif-studio.sh                              # sans --question ; attendu : « Tout est en ordre. »
> cd ~/studio && .venv/bin/python scripts/demo.py --vider       # attendu : « Tout est prêt. »
> ```
>
> Le code est gelé jusqu'à la démo : aucune modification.

Adresse : **https://tour.<tailnet>.ts.net:8443** (depuis un appareil du tailnet).
Mode présentation (public non technique) : **https://tour.<tailnet>.ts.net:8443/?presentation=1**.

Les questions, parcours et article ci-dessous ont été choisis parmi des concepts dont **toutes les pages
citées en preuve passent le contrôle strict** (libellé ou alias présent sur la page ou une voisine), et
dont aucune preuve ne vient des 3 diaporamas LLM (texte surtout en images). Le cache de secours et le
journal ne contiennent que ces questions (`scripts/demo.py --vider`).

## Déroulé

| Temps | Onglet | Geste | Ce qu'on montre |
|---|---|---|---|
| 0:00 – 0:40 | Explorer | Cocher « Ponts entre matières seulement », puis le décocher ; chercher « AFC » | Le graphe des 5 matières, couleurs par année, ponts en trait épais ; la fiche de l'AFC : prérequis, ce qui l'utilise, documents avec les pages (cliquer un « p. N » : le PDF s'ouvre à la page) |
| 0:40 – 2:40 | Question | Poser Q1, puis Q3, puis Q5 (Q2 et Q4 en réserve) | Étapes affichées tout de suite, réponse en flux, renvois [n] cliquables vers la page du PDF, concepts utilisés allumés dans le graphe, temps en bas |
| 2:40 – 3:40 | Parcours | P1 (AFC), puis P2 (K plus proches voisins) | P1 : l'ACP et ses briques de 1re année avant l'AFC, chacune avec sa page de cours. P2 : un concept de 3e année qui repose sur quatre notions de 1re année |
| 3:40 – 4:40 | Article | Choisir A1, puis poser QA | Concepts du cours qu'il mobilise, parcours pour le lire, question limitée à l'article (sources de l'article seul) |
| 4:40 – 5:00 | — | — | Tout tourne sur la tour de l'équipe (gpt-oss 20B, ou Gemma 4 12B au choix ; bge-m3), rien ne sort du tailnet |

## Questions

| | Année | Question | Concepts de départ | Sources attendues |
|---|---|---|---|---|
| Q1 | 1A | Que sont les profils-lignes et les profils-colonnes en AFC ? | Profils-lignes et profils-colonnes, AFC | Cours d'AFC (p. 8 et 9) |
| Q2 | 1A | Comment fonctionne l'algorithme des centres mobiles (k-means) ? | Centres mobiles (k-means) | Cours de classification automatique |
| Q3 | 2A | Qu'est-ce que l'erreur out-of-bag d'une forêt aléatoire ? | Erreur OOB, forêt aléatoire | Cours « Bagging et forêts aléatoires » |
| Q4 | 2A | Comment interpréter un rapport de cotes dans une régression logistique ? | Rapport de cotes, régression logistique | Cours « La régression logistique » |
| Q5 | 3A | En quoi Q-learning est-il off-policy alors que SARSA est on-policy ? | On-policy/off-policy, Q-learning, SARSA | Cours de RL (Q-learning, introduction) |

## Parcours

| | Concept | Ce qu'on montre |
|---|---|---|
| P1 | Analyse factorielle des correspondances (AFC), `concept:afc` | 15 notions de 1re année, de « Centre de gravité » à l'ACP, chacune avec sa page de cours (seul « Endomorphisme symétrique » n'a pas de page : le cours ne le traite pas en détail) |
| P2 | K plus proches voisins, `concept:knn` | Pont 1A → 3A : centre de gravité, centrage-réduction, distance euclidienne, similarité et dissimilarité, puis le KNN (3e année) |

## Article

| | Article | Ce qu'on montre |
|---|---|---|
| A1 | *Assessing K-Nearest Neighbors Imputation Methods for Missing Data: A Simulation Study* (2025, `document:article.ml-dl.assessing-k-nearest-neighbors`) | 2 concepts du cours (KNN, similarité et distances), parcours de 1re à 3e année, puis la question QA |
| QA | « Quelle question cet article étudie-t-il, et avec quelles données ? » | Réponse citant seulement l'article (choix de la distance pour l'imputation KNN) |

Bloc lu par `scripts/demo.py` (ne pas changer le format des lignes) :

```demo
question: Que sont les profils-lignes et les profils-colonnes en AFC ?
question: Comment fonctionne l'algorithme des centres mobiles (k-means) ?
question: Qu'est-ce que l'erreur out-of-bag d'une forêt aléatoire ?
question: Comment interpréter un rapport de cotes dans une régression logistique ?
question: En quoi Q-learning est-il off-policy alors que SARSA est on-policy ?
parcours: concept:afc
parcours: concept:knn
article: document:article.ml-dl.assessing-k-nearest-neighbors
question-article: Quelle question cet article étudie-t-il, et avec quelles données ?
```

## Avant la séance

Ce soir, depuis le Mac :

```bash
ssh tour 'touch ~/.reste-eveillee'               # bloque l'auto-veille (déjà présent le 2026-12-06)
ssh tour tour-veille statut                       # « Drapeau ACTIF »
ssh tour '~/studio/scripts/verif-studio.sh'       # « Tout est en ordre. »
```

Puis couper le Wi-Fi du Mac, passer par le partage de connexion du téléphone, ouvrir
https://tour.<tailnet>.ts.net:8443 et dérouler la démo une fois. C'est le test le plus proche du réseau
de l'ESSAI. Enregistrer une courte vidéo d'écran de Q1 (plan de secours hors ligne), et copier
`graph/apercu.html` du dernier graphe sur le Mac.

Le cache est rempli par `ssh tour 'cd ~/studio && .venv/bin/python scripts/demo.py --vider'` (fait le
2026-12-07 ; à relancer si le graphe ou l'index change, et toujours en dernier après `pytest` ou
`scripts/test-page.sh`, qui écrivent aussi dans le cache et le journal).

À l'ESSAI, 10 minutes avant : ouvrir la page (elle appelle `/api/prechauffer`, qui charge gpt-oss pour
60 min) ; le voyant en haut à droite doit être vert, « gpt-oss 20B prêt ». Ne pas changer de modèle
pendant la démo (25 à 40 s pour revenir à gpt-oss). Sinon : `/api/sante` dans le
navigateur. Si le Wi-Fi bloque Tailscale : partage de connexion du téléphone.

Après la séance : `ssh tour 'rm -f ~/.reste-eveillee'` ; le journal de la séance est dans
`~/studio/data/journal.jsonl`.

## Plan de secours

| Problème | Ce qui se passe | Que faire |
|---|---|---|
| Ollama ne répond pas (arrêté, injoignable) | L'appli sert aussitôt la réponse enregistrée, avec le badge « réponse enregistrée » | Continuer : les 6 questions de ce fichier sont en cache |
| Ollama bloqué (aucun premier mot) | L'appli attend 45 s, puis sert la réponse enregistrée | Pendant l'attente, montrer les sources [n] déjà affichées et le graphe allumé |
| Question hors de cette liste et Ollama en panne | Message d'erreur | Revenir à Q1–Q5 |
| Le Wi-Fi de l'ESSAI bloque Tailscale | La page ne s'ouvre pas | Partage de connexion du téléphone |
| La tour dort | Injoignable : le Wake-on-LAN ne marche que depuis la maison | Hors ligne : `graph/apercu.html` sur le Mac (explorateur et fiches) et la vidéo de Q1 |
