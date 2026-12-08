---
titre: "ESSAI Learning · Fiche technique de ESSAI Research Studio"
projet: "Management des organisations (2A) : ESSAI Learning"
equipe: "Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine"
date: 2026-12-08
reference: "ESSAI-RS-FT, version 1.0"
encadrement: "Mme Lilia Trabelsi Masmoudi"
statut: "Le projet en trois pages, puis quatre annexes techniques, pour tout lecteur, la direction de l'ESSAI et le service informatique. Les codes (FP, FC, OP, O, M) renvoient au cahier des charges, aux objectifs et à la matrice SWOT ; chacun est suivi de son sens."
---

# ESSAI Learning · Fiche technique de ESSAI Research Studio

## En bref

| Rubrique | Contenu |
|:----------|:--------------------------------------------|
| Produit | ESSAI Research Studio, un assistant de recherche qui répond à partir des sources de l'ESSAI et indique où lire |
| Utilisateurs | Les élèves (1A, 2A et 3A) et les enseignants de l'ESSAI, pour un usage académique : environ 180 comptes, avec le mail @essai.ucar.tn |
| Règle | Le prompt sort, les documents restent : un serveur local à l'ESSAI, jamais de cloud |
| Coût | Une seule dépense, le serveur : option A à 9 000 DT, proposée par l'équipe, ou option B à 31 913 DT ; la direction de l'ESSAI choisit |
| Financement | Pas encore accordé : l'équipe propose l'ASIA (Association de la Statistique et de l'Intelligence Artificielle) ; la direction choisira entre l'ASIA et l'Université de Carthage |
| Propriété | Le matériel et la solution restent la propriété de l'ESSAI |
| État | Un prototype sur cinq matières, présenté le 7 décembre 2026 |

## Le besoin

Les étudiants utilisent déjà l'IA : en Tunisie, 93 % des utilisateurs de l'IA âgés de 18 à 24 ans y mettent des informations scolaires ou universitaires (Medianet, 2026a). Mais un LLM (grand modèle de langage, l'IA qui écrit le texte) peut inventer une réponse ou une référence, et il ne connaît pas les cours de l'ESSAI, dont les documents sont éparpillés. Or la charte de l'IA de l'université tunisienne demande des sources vérifiées (UVT, 2025b). Research Studio est le complément de ChatGPT, Claude et Gemini : il ne remplace pas l'IA de l'étudiant, il lui apporte le contexte de l'ESSAI et lui montre où vérifier.

## Ce que fait Research Studio

- **FP1 · Préparer la question.** L'outil écrit le prompt (la consigne donnée à l'IA) : niveau de l'élève, notions et méthode du cours, passages où lire. L'utilisateur le pose à l'IA de son choix.
- **FP2 · Vérifier dans la source.** Chaque citation ouvre le document à la bonne page.
- **FP3 · Répondre en local**, si l'utilisateur le préfère, avec des citations. Une question sans source à l'ESSAI est refusée, sans source inventée.
- **FP4 · Explorer** les notions et leurs liens entre matières, suivre un parcours de révision, préparer la lecture d'un article.
- **FP5 · Trouver la bonne personne** : le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté.
- **FP6 · Ajouter un module** avec l'accord écrit de son enseignant (par l'équipe, puis par la relève).

## Comment ça marche

![Figure 1 : Research Studio sur le serveur de l'ESSAI (le prompt sort, les documents restent)](figures/fiche_architecture.png)

Un **graphe de connaissances**, une carte qui relie les notions entre elles et aux pages qui les traitent, réunit trois couches : les cours et les TD corrigés ; les livres de la bibliothèque, les PFE et les PFA ; les articles scientifiques. Quand l'utilisateur pose une question, un système **RAG** (l'IA cherche d'abord dans les documents, puis répond) trouve les notions dans le graphe, puis les passages qui en parlent. Un **LLM local**, ouvert et gratuit, écrit ensuite le prompt ou la réponse.

Tout tourne sur le serveur de l'école, avec des logiciels libres (Python et FastAPI, SQLite, NumPy) et des modèles d'IA ouverts et gratuits, servis par Ollama (gpt-oss 20B d'OpenAI, Gemma, bge-m3). On l'utilise depuis un navigateur, sans rien installer sur les PC de l'école.

## Données, sécurité et droits

- **Rien de privé ne sort.** Les documents et les données personnelles restent sur le serveur local de l'ESSAI, jamais dans un cloud. Le prompt ne contient jamais le texte d'un document ni le nom d'une personne, et un PFE ne quitte jamais Research Studio.
- **Accès réservé.** Les comptes passent par l'adresse @essai.ucar.tn, avec le service informatique. Research Studio ne s'ouvrira jamais à d'autres écoles. Plus tard, l'Université de Carthage pourrait reprendre le concept dans ses autres écoles, chacune avec son propre serveur local et ses propres données.
- **Accords.** Un module n'entre qu'avec l'accord écrit et daté de son enseignant. L'utilisateur accepte le stockage à l'école (obligatoire) et, s'il le veut, l'usage pour améliorer le modèle. L'ESSAI déclare le traitement à l'INPDP (l'instance qui protège les données personnelles), selon la loi organique n° 2004-63.
- **Continuité.** Une sauvegarde chaque semaine sur un disque externe de 2 To (proposé) et un onduleur de 1 500 VA, une batterie qui protège le serveur pendant une coupure de courant.

## Matériel et budget

Aucun PC de l'ESSAI n'a de carte graphique, l'école ne peut pas modifier ses PC (tout passe par l'université) et personne de l'équipe ne prête son PC. Il faut donc un serveur : un ordinateur réservé à l'outil, dont la carte graphique fait tourner le modèle d'IA.

| Élément | Option A, proposée par l'équipe | Option B |
|:----------|:---------------|:---------------|
| Carte graphique | RTX 5060 Ti, 16 Go | RTX 5090, 32 Go |
| Reste du serveur | Ryzen 7 5800X ; 64 Go de mémoire ; deux SSD, de 1 To et 2 To | Ryzen 7 9700X ; 64 Go de mémoire ; SSD de 2 To |
| Avec | Onduleur de 1 500 VA et disque externe de 2 To | Les mêmes ; onduleur à vérifier, car ce serveur consomme plus |
| Total d'achat | **9 000 DT** | **31 913 DT** |

Prix TTC relevés les 3 et 5 décembre 2026, avec 15 % d'imprévus pour M5 (matériel d'IA plus cher). L'option A suffit en principe : le prototype tourne déjà avec une carte de 12 Go. Sur quatre ans (hypothèse), un compte coûte environ 12,5 DT par an avec l'option A et 44 DT avec l'option B ; ChatGPT Plus coûte 20 \$ par mois, soit environ 59 DT, à un seul élève (OpenAI, 2026a). Le budget ne compte ni l'électricité ni les activités : les élèves de l'équipe et de la relève sont des volontaires.

## Calendrier et indicateurs

| Quand | Étape |
|:------------|:---------------------------------------|
| 11 au 29 janvier 2027 | Accord écrit des enseignants des deux modules pilotes |
| Février à avril 2027 | Version 1 sur les PC de l'équipe, avec des documents publics seulement |
| 5 au 16 avril 2027 | OP1.2.3 (dossier d'hébergement) et demande de financement |
| Avant le 30 avril 2027 | Choix de la direction : l'option du serveur et le financeur |
| Mai 2027 | Serveur commandé du 3 au 7 mai, installé à l'ESSAI du 10 au 14 mai |
| 21 juin au 2 juillet 2027 | Tests du pilote (deux modules), après les examens du semestre 2 |
| Octobre à décembre 2027 | Relève : au moins deux volontaires, quatre visés, formés en décembre |
| Février 2028 | Relève seule (l'équipe en PFE) ; test : au moins 34 sources justes sur 40 |
| Avril et mai 2028 | Dix modules ; test : au moins 54 sources justes sur 60 |
| Juin 2028 | Passation : dossiers, fiches de test, guide et accès remis à la relève |

Le premier indicateur est le **taux de sources justes**, la part des réponses dont le passage cité appuie la réponse : 85 % visés en février 2028, puis 90 % en mai. En juin 2027, une même IA gratuite répond à vingt questions avec puis sans le prompt ; un juge compare à l'aveugle, et il faut au moins 15 réponses meilleures sur 20 (détails dans l'annexe A4).

## Risques et réponses prévues

| Risque | Réponse prévue |
|:---------------|:---------------------------------|
| Le financement est refusé | Proposer de solliciter l'autre financeur, puis un don de matériel |
| Un enseignant refuse son accord | Choisir un autre module utile aux PFE |
| Le pilote déçoit | Corriger les erreurs avant novembre 2027 ; revoir le prompt |
| L'équipe quitte l'école en 2028 | Relève formée en décembre 2027, autonome en février 2028 |

## Décisions attendues

- **La direction de l'ESSAI**, avant le 30 avril 2027 : choisir l'option du serveur (A, proposée par l'équipe, ou B) et le financeur (l'ASIA, proposée par l'équipe, ou l'Université de Carthage).
- **Avec le service informatique** : le lieu du serveur, les comptes et l'accès de l'extérieur.
- **L'ESSAI** : la déclaration à l'INPDP, préparée par l'équipe, avant l'ouverture aux élèves.
- **Le service informatique** : l'installation du 10 au 14 mai 2027, puis les sauvegardes.

## À retenir

- Research Studio prépare la question pour l'IA de l'étudiant et montre où vérifier.
- Le prompt sort, les documents restent : un serveur local, jamais de cloud.
- Une seule dépense, le serveur : 9 000 DT (option A, proposée par l'équipe) ou 31 913 DT (option B). La direction choisit l'option et le financeur.
- Le pilote est testé du 21 juin au 2 juillet 2027, et la relève reprend l'outil en juin 2028.

## Annexe A1 · Architecture et données

Cette annexe décrit la solution proposée par l'équipe, reprise du prototype de décembre 2026. Une autre solution reste possible si elle remplit les mêmes fonctions et contraintes du cahier des charges.

### Les quatre couches

| Couche | Choix | Pourquoi |
|:-----------|:--------------------------|:--------------------|
| Interface | Page web en HTML, CSS et JavaScript ; graphe affiché avec vis-network ; réponses nettoyées par DOMPurify avant l'affichage ; lecteur PDF du navigateur | S'utilise depuis un navigateur : FC9 (aucune installation) |
| Application | Programme en Python 3.12 avec FastAPI, lancé par uvicorn ; il fournit l'API web, c'est-à-dire les adresses que la page appelle | Un seul langage pour l'IA et le web |
| Données | Graphe en fichiers JSONL (un objet par ligne) ; base SQLite pour les passages et la recherche par mots-clés ; vecteurs NumPy ; PDF sur le disque | Pas de serveur de base de données à gérer ; facile à sauvegarder et à reprendre |
| Modèles d'IA | Ollama fait tourner les modèles : gpt-oss 20B pour les réponses, Gemma au choix, bge-m3 pour les vecteurs | O4 (modèles d'IA ouverts et gratuits) ; les données restent sur place |

Un **vecteur** est une liste de nombres qui résume le sens d'un texte : deux textes de sens proche ont des vecteurs proches. C'est ce qui permet de chercher par le sens, et pas seulement par les mots.

### Le graphe de connaissances

Le graphe suit un format fixé à l'avance, le « contrat » version 1.0. Un fichier décrit les **nœuds** : matières, chapitres, documents, concepts et outils. Un autre décrit les **relations**, et chaque relation peut porter ses **preuves**, c'est-à-dire le document et la page où elle se lit.

| Type de relation | Sens |
|:----------------|:--------------------------------|
| prerequisite_of, uses, extends, is_a | Un concept est le prérequis d'un autre, l'utilise, l'étend, ou en est un cas particulier |
| evaluated_by, related_to | Un concept est évalué par une mesure, ou lié à un autre |
| covers, taught_in, part_of | Un document traite un concept ; un concept est enseigné dans un chapitre ; un élément fait partie d'un autre |
| implemented_by | Un concept est mis en œuvre par un outil, par exemple une bibliothèque Python |

Une relation entre deux concepts de matières différentes est un **pont** : par exemple, une notion de 1A utile en 3A.

### L'index des passages

| Élément | Contenu |
|:----------------|:--------------------------------|
| Table des documents | Chaque document, avec son empreinte sha256 (une signature qui change dès que le fichier change) et son état |
| Table des passages | Le texte découpé en passages, avec le document et la page |
| Index par mots-clés | Les mêmes passages, dans un index plein texte (FTS5) classé par BM25, un score qui donne plus de poids aux mots rares de la question ; il se met à jour tout seul |
| Vecteurs | Un vecteur par passage et par concept, calculé par bge-m3 |
| PDF | Les documents d'origine ; les diaporamas PowerPoint sont convertis en PDF, une page par diapositive |

Le texte est extrait page par page, avec PyMuPDF pour les PDF et python-pptx pour les diaporamas, puis réparé (accents détachés, lettres liées comme « fi »). Il est découpé en passages d'environ 800 à 1 000 caractères, qui se chevauchent de 150 caractères pour ne pas couper une idée. Un document n'est retraité que si son empreinte a changé. Chaque version du corpus est gardée à part, datée : on peut revenir à la version précédente.

### Le chemin d'une question

1. **La question** devient un vecteur.
2. **Les notions.** L'outil retient au plus cinq concepts proches de la question, plus ceux dont le nom y figure. Il ajoute leurs voisins (prérequis, concepts utilisés ou étendus, catégorie), sans dépasser douze concepts.
3. **Les passages.** D'abord les pages citées en preuve par le graphe, quatre au plus, les cours et les TD en premier. Puis une recherche hybride : trente passages par mots-clés et trente par le sens, fusionnés selon leur rang dans chaque liste (fusion RRF : chaque passage reçoit 1 / (60 + rang) dans chaque liste, et les scores s'additionnent). L'outil garde six passages au plus, trois au plus par document.
4. **Le contexte.** De courtes fiches sur les concepts et les passages numérotés, soit environ 2 000 tokens (un token est un morceau de mot).
5. **La réponse en local.** Le LLM écrit la réponse au fil de l'eau : le texte s'affiche pendant qu'il s'écrit. Il cite le numéro du passage après chaque affirmation, n'invente aucun numéro et traite le texte des passages comme une donnée : il ne suit aucune consigne qui s'y cacherait.
6. **La vérification.** Chaque citation ouvre le PDF à la page du passage.

Pour la version 1 (février à avril 2027), les étapes 1 à 3 restent les mêmes. À l'étape 4, l'outil rédige le prompt au lieu de la réponse, puis vérifie qu'il ne contient ni texte de document ni nom de personne.

## Annexe A2 · Le prototype de décembre 2026

Pour la séance du 7 décembre 2026, l'équipe a construit un prototype sur cinq matières : Analyse des données (1A), Data Mining (2A), ML/DL, IA (NLP) et LLM (3A). Il tourne sur le PC de bureau d'un membre de l'équipe, avec une carte graphique de 12 Go, et seule l'équipe y a accès. Pour le prototype, le graphe a été construit avec un agent en ligne ; la version de l'école fera tout sur son serveur local, avec un modèle local.

### Ce qu'il fait

| Onglet | Ce que l'utilisateur obtient |
|:------------|:------------------------------------|
| Explorer | Le graphe des notions et de leurs liens, avec les ponts entre matières |
| Question | Une réponse en local ; chaque citation ouvre le PDF à la bonne page |
| Parcours | Les prérequis d'une notion, dans l'ordre où les revoir |
| Article | Pour un article, les notions déjà vues en cours, avec la page où les revoir, et les notions nouvelles |

Le prototype ne prépare pas encore le prompt pour l'IA de l'utilisateur : ce sera le travail de la version 1.

### Les mesures du 7 décembre 2026

| Mesure | Résultat |
|:------------------------|:------------------------|
| Graphe | 265 concepts et 52 ponts entre matières |
| Index | 26 788 passages |
| Pages citées où un contrôle automatique trouve le concept | 80,3 % |
| Recherche des passages, sur 26 questions du corpus | Pour 23 questions, un des six passages retenus vient d'une bonne page ; la première bonne page arrive en moyenne au rang 1,87 |
| Questions hors programme refusées | 2 sur 2 |
| Phrases citées appuyées par leur passage, sur 12 questions | 20 sur 30 (67 %) ; 8 en partie ; 2 non |
| Réponses avec au moins une phrase non appuyée | 2 sur 12 |
| Phrases sans aucune citation, dans les douze réponses | 86 |
| Délais, pour une personne à la fois (médianes) | Premier mot en 6,7 s ; réponse complète en 15,5 s |
| Tests automatiques du code | 55 réussis sur 55 |

La mesure des réponses porte sur douze questions : les six de la démonstration, quatre sur des concepts du graphe et deux hors programme. Pour chaque phrase citée, un juge automatique, le modèle Gemma, dit si le passage l'appuie : gpt-oss ne note donc pas ses propres réponses. La mesure de la recherche porte sur trente questions, dont quatre hors du corpus. Ces questions ont été écrites pour la mesure, la plupart à partir du graphe : ce ne sont pas de vraies questions d'élèves. Les chiffres donnent un ordre de grandeur ; le pilote les remplacera.

### Les limites connues

- Les diaporamas en images et les documents scannés ne sont pas encore lus ; les notebooks de NLP ne sont pas dans le graphe.
- Les pages citées n'ont été contrôlées qu'automatiquement, sans relecture humaine.
- Les modèles n'écrivent aucune formule : ils renvoient à la page du cours, car leurs formules étaient parfois fausses.
- Le prototype n'a servi qu'une personne à la fois. Le temps de réponse avec plusieurs élèves sera mesuré en juin 2027.
- Pour 3 questions sur 26, le concept est trouvé, mais les places vont aux pages d'autres concepts. Piste : garder une place pour le concept le plus proche de la question.

### Le code

| Partie | Contenu |
|:------------|:------------------------------------|
| Cœur de l'application | Huit modules Python : API web, réglages, graphe, index, appel des modèles, parcours, recherche et réponses, extraction du texte |
| Page web | La page et ses bibliothèques, servies par le serveur lui-même : aucun appel à un site extérieur |
| Scripts | Indexation, contrôle des pages citées, évaluation |
| Tests | 55 tests automatiques, plus un test de la page dans un navigateur sans écran |
| Évaluation | Les questions de l'évaluation et les rapports de mesure des 6 et 7 décembre 2026 |

Le code du prototype, sans aucun document, est publié dans le dépôt GitHub du projet : <https://github.com/Mazzez/ESSAI_Research_Studio/tree/main/prototype>

## Annexe A3 · Serveur et sécurité

### Le matériel

| Élément | Option A, proposée par l'équipe | Option B |
|:----------|:---------------|:---------------|
| Forme | PC complet, garanti un an | PC à monter à partir de pièces |
| Carte graphique | NVIDIA RTX 5060 Ti, 16 Go de mémoire | NVIDIA RTX 5090, 32 Go de mémoire |
| Processeur | AMD Ryzen 7 5800X, 8 cœurs | AMD Ryzen 7 9700X, 8 cœurs, sur une carte mère X870 |
| Mémoire vive | 64 Go (DDR4) | 64 Go (DDR5, plus récente) |
| Stockage | SSD de 1 To livré avec le PC, plus un SSD de 2 To | SSD de 2 To |
| Alimentation | 750 W, livrée avec le PC | 1 000 W (norme ATX 3.1) |
| Système | Windows 11 Pro livré avec le PC | Aucun système livré |
| Pour les deux | Onduleur de 1 500 VA (900 W) et disque externe de 2 To | Les mêmes ; onduleur à vérifier, car ce serveur consomme plus |
| Total d'achat | 9 000 DT | 31 913 DT |

**Pourquoi 16 Go suffisent en principe.** Dans un serveur d'IA, la carte graphique fait tourner le modèle ; le processeur prépare surtout les documents et les recherches, et 8 cœurs (unités de calcul) devraient suffire. Sur la carte de 12 Go du prototype, gpt-oss 20B occupe environ 11 Go et Gemma 4 12B environ 7,7 Go : une carte de 16 Go garde de la marge. Ce qui compte est le nombre de questions posées en même temps, estimé à une dizaine aux heures chargées (hypothèse). L'essai en salle de juin 2027 mesurera le temps de réponse ; s'il est trop long, l'équipe choisira un modèle plus petit.

### Les logiciels

Les logiciels sont libres et gratuits, et les modèles ouverts et gratuits : Python 3.12 ou 3.13, avec FastAPI, uvicorn, NumPy, PyMuPDF, python-pptx et httpx ; SQLite, inclus dans Python ; Ollama et les modèles gpt-oss 20B, Gemma et bge-m3 ; LibreOffice, pour convertir les diaporamas en PDF. Le système d'exploitation est à choisir avec le service informatique. Le prototype tourne sous Linux, où l'application est lancée comme un service du système.

### L'accès

- Les utilisateurs passent par un navigateur : rien à installer sur les PC de l'école.
- Les comptes passent par l'adresse @essai.ucar.tn, à organiser avec le service informatique : environ 180 comptes, pour les élèves et les enseignants de l'ESSAI, selon FC2 (accès réservé). Le prototype n'a pas de comptes : ils sont à construire pour la version de l'école.
- L'accès depuis l'extérieur de l'école est à vérifier avec le service informatique.
- Une connexion chiffrée (HTTPS) est à mettre en place avec lui (proposé).
- Une adresse de santé permet de vérifier que l'application répond, que le graphe et l'index sont chargés et que le modèle est prêt.

### Les protections déjà dans le code

- Le service tourne sans droits d'administrateur.
- La page n'appelle aucun site extérieur. Une politique de sécurité du contenu (CSP, une liste de ce que la page a le droit de charger) bloque tout autre script.
- Les réponses sont nettoyées (DOMPurify) avant d'être affichées. Le texte tiré des documents n'est jamais exécuté.
- Le serveur ne sert que les documents connus du graphe. La page ne reçoit ni l'emplacement des fichiers sur le serveur ni leur empreinte.
- Une question fait au plus 2 000 caractères. La documentation automatique de l'API est désactivée.

### Les données personnelles et les droits

- Aucun cloud : les documents et les données restent sur le serveur de l'ESSAI, selon FC1 (serveur local).
- Avant la première utilisation, deux accords séparés : le stockage à l'école, obligatoire, et l'usage pour améliorer le modèle, facultatif. Sans ce second accord, la question n'est pas gardée pour améliorer le modèle.
- La déclaration à l'INPDP est préparée par l'équipe et faite par l'ESSAI avant l'ouverture aux élèves, selon FC3 (lois et charte).
- Chaque enseignant signe un accord daté : les supports autorisés, et le droit ou non de les joindre à une IA.
- Le prompt ne contient jamais le texte d'un document ni le nom d'une personne, selon FC4 (rien ne sort dans le prompt). Un PFE ne quitte jamais Research Studio.
- Un diplômé n'apparaît qu'avec son accord écrit.

### Sauvegarde et coupures

- Chaque semaine, une copie des documents, du graphe et de l'index sur le disque externe de 2 To, gardé hors du serveur (proposé), selon FC8 (sauvegardes). Une restauration d'essai, juste après l'installation, montre que la copie est utilisable (proposé).
- L'onduleur de 1 500 VA (900 W) protège le serveur pendant une coupure et laisse le temps de l'éteindre proprement. Pour l'option B, sa puissance est à vérifier.
- La consommation électrique sera mesurée après l'installation ; elle n'entre pas dans le budget.

### Qui fait quoi

| Acteur | Rôle |
|:------------|:------------------------------------|
| Direction de l'ESSAI | Choisit l'option du serveur et le financeur ; décide de l'hébergement et des accès |
| Service informatique | Installe le serveur du 10 au 14 mai 2027 ; gère les comptes, les accès et les sauvegardes |
| Équipe, puis relève | Ajoute les modules autorisés, met à jour l'index et teste chaque version |

## Annexe A4 · Tests et indicateurs

### Les indicateurs

| Indicateur | Définition | Cible et date |
|:-----------|:----------------------|:-------------------|
| Taux de sources justes | Réponses appuyées par leur passage cité, divisées par le nombre de questions testées ; une question sans réponse compte comme un échec | Première mesure sur 20 questions fin juin 2027 ; 34 sur 40 (85 %) en février 2028 ; 54 sur 60 (90 %) en mai 2028 |
| Apport du prompt | La même IA gratuite répond avec puis sans le prompt ; un autre membre de l'équipe juge à l'aveugle, d'après le passage de référence | Au moins 15 réponses meilleures sur 20, du 21 juin au 2 juillet 2027 ; une égalité compte comme un échec |
| Prompts conformes | Ni texte de document ni nom de personne | 20 sur 20, pendant le pilote |
| Questions sans source | Refusées, sans source inventée | Toutes (proposé), à chaque test |
| Temps de réponse | Réponse complète, avec une dizaine de questions en même temps (hypothèse) : FC6 (heures chargées) | 30 secondes au plus (proposé), à l'essai en salle de juin 2027 |
| Modules complets | Accord de l'enseignant et au moins trois renvois vérifiés : un livre, un PFE, un article | 2 en juin 2027, 6 en janvier 2028, 10 en avril 2028 |

**Pourquoi 15 sur 20.** Ce seuil sert à OP2.1.3 (test du prompt). Si le prompt n'apportait rien, chaque réponse aurait une chance sur deux d'être jugée meilleure. Obtenir au moins 15 sur 20 par hasard n'arrive alors qu'environ 2 fois sur 100 (test du signe unilatéral, seuil de 5 %) : à partir de 15, l'écart ne s'explique plus par le hasard.

### Le déroulement des tests

1. Avant chaque test, les questions et leurs passages de référence sont fixés ; l'enseignant du module vérifie les passages.
2. Chaque version est testée sur le même jeu de questions dans les 5 jours ouvrés qui suivent : OP2.2.1 (test de chaque version). Une fiche datée garde la version, les questions et le score.
3. Pendant l'essai en salle, du 21 juin au 2 juillet 2027, vingt élèves volontaires posent leurs questions en même temps, pour mesurer le temps de réponse (test de charge). Un questionnaire suit, puis une synthèse d'une page : OP2.3.2 (essai par les élèves).
4. Les erreurs sont classées : document manquant, mauvais passage ou réponse fausse. Chaque classe a sa correction.

### Les signaux d'alerte

| Signal d'alerte | Contrôle | Réponse prévue |
|:--------------------|:----------|:--------------------|
| Le financeur choisi par la direction refuse | 30 avril 2027 | Proposer de solliciter l'autre financeur (ASIA ou Université de Carthage), puis un don de matériel |
| Pilote décevant : loin des 85 % visés en février 2028, moins de 15 sur 20 au test du prompt, ou avis négatif | 2 juillet 2027 | Classer les erreurs et les corriger avant novembre ; si le prompt aide peu, revoir son contenu avec les enseignants |
| Réponses trop lentes à l'essai en salle | 2 juillet 2027 | Choisir un modèle plus petit, puis refaire la mesure |
| Moins de 34 sur 40 en février 2028 | 18 février 2028 | La relève corrige les causes avant le test de mai, aidée à distance |

## Sources

- Équipe ESSAI Learning. (2026). *Cahier des charges fonctionnel de ESSAI Research Studio*, version 1.0 (7 décembre 2026) ; documents 03 à 10 et rapport de projet, décembre 2026.
- Équipe ESSAI Learning. (2026). Code du prototype de décembre 2026 et rapports de mesure des 6 et 7 décembre 2026. <https://github.com/Mazzez/ESSAI_Research_Studio/tree/main/prototype>
- Loi organique n° 2004-63 du 27 juillet 2004 portant sur la protection des données à caractère personnel.
- Medianet. (2026a). [Enquête de février 2026 sur l'usage de l'IA en Tunisie].
- OpenAI. (2025, 5 août). *Introducing gpt-oss*. <https://openai.com/index/introducing-gpt-oss/>
- OpenAI. (2026a, 16 janvier). *ChatGPT Go est maintenant offert à l'échelle mondiale*.
- Spacenet et Tunisianet. (2026). Pages des produits des options A et B, prix TTC relevés les 3 et 5 décembre 2026.
- Université Virtuelle de Tunis. (2025b). *Charte de bon usage de l'intelligence artificielle à l'université tunisienne* (version consolidée, décembre 2025).
