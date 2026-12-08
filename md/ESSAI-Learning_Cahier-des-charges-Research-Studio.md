---
titre: "ESSAI Learning · Cahier des charges fonctionnel de ESSAI Research Studio"
projet: "Management des organisations (2A) : ESSAI Learning"
equipe: "Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine"
date: 2026-12-07
---

# ESSAI Learning · Cahier des charges fonctionnel de ESSAI Research Studio

## Identification du document

| Rubrique | Contenu |
|:----------|:----------------------------------|
| Référence | ESSAI-RS-CdCF, version 1.0 |
| Date | 7 décembre 2026 |
| Produit | ESSAI Research Studio, assistant de recherche documentaire de l'ESSAI |
| Démarche | Cahier des charges fonctionnel, selon la norme NF EN 16271 (février 2013) |
| Maître d'ouvrage (pour qui le produit est fait) | ESSAI, propriétaire du matériel et de la solution |
| Maître d'œuvre (qui le réalise) | Équipe ESSAI Research Studio : Ben Hamad Bacem, Chouchene Ibtihel, Dhaouadi Ela, Mazzez Mohamed Amine |
| Financement du serveur | Pas encore accordé : l'équipe propose l'ASIA (Association de la Statistique et de l'Intelligence Artificielle) ; la direction de l'ESSAI choisira entre l'ASIA et l'Université de Carthage |
| Encadrement | Mme Lilia Trabelsi Masmoudi, Management des organisations (2A) |

## Suivi des versions

| Version | Date | Auteur | Objet |
|:------|:----------|:----------|:--------------------|
| 1.0 | 7 décembre 2026 | Équipe ESSAI Research Studio | Première version, établie après le prototype présenté le 7 décembre 2026 |

## Comment lire ce document

- **La démarche.** Ce cahier des charges suit la démarche de la norme NF EN 16271. Il exprime le besoin en **fonctions de service** (ce que Research Studio doit permettre de faire) et en **contraintes** (ce qui limite les solutions possibles), sans imposer de solution. Chaque fonction reçoit un **critère d'appréciation** (comment on la juge), un **niveau** (la valeur à atteindre) et une **flexibilité** (la marge acceptée sur ce niveau).
- **Les repères de ce document.** FP : fonction principale, c'est-à-dire un service rendu à l'utilisateur. FC : fonction contrainte, c'est-à-dire une limite que toute solution doit respecter. RM : règle métier. UC : cas d'utilisation (*use case*). L : lot de livraison.
- **Les codes repris des autres documents.** OS, OT et OP désignent les objectifs stratégiques, tactiques et opérationnels. F, Fa, O et M désignent les forces, les faiblesses, les opportunités et les menaces de la matrice SWOT. Chaque code est suivi de son sens.
- **La flexibilité.** Elle est notée de 0 à 3, pour ne pas la confondre avec les forces F1 à F6 de la matrice SWOT.

| Flexibilité | Sens |
|:------|:------------------------------|
| 0 | Nulle : niveau impératif, sans marge |
| 1 | Faible : niveau peu négociable |
| 2 | Moyenne : niveau négociable |
| 3 | Forte : niveau très négociable |

## I. Contexte et définition du projet

### Le contexte

L'École Supérieure de la Statistique et de l'Analyse de l'Information (ESSAI) est un établissement public de l'Université de Carthage. Elle compte environ 55 élèves ingénieurs par niveau (1A, 2A et 3A) et une vingtaine d'enseignants, soit environ 180 comptes possibles. Le projet répond au sujet ESSAI Learning du cours de Management des organisations : concevoir une plateforme de partage de ressources et d'e-learning qui réponde aux besoins des étudiants et des enseignants de l'école.

Le projet part d'un constat de l'équipe, qu'un questionnaire auprès des élèves permettra de confirmer : les étudiants lisent moins les livres et les articles liés à leurs études et se tournent vers des assistants d'intelligence artificielle (IA). En Tunisie, 93 % des utilisateurs de l'IA âgés de 18 à 24 ans y mettent des informations scolaires ou universitaires (Medianet, 2026a). Or un LLM (grand modèle de langage) peut inventer une réponse ou une référence : même avec un RAG, des outils juridiques professionnels se trompent dans 17 à 33 % des cas (Magesh et al., 2025). La charte de bon usage de l'IA de l'université tunisienne sanctionne les références inventées (UVT, 2025b).

Une contrainte matérielle pèse sur toute solution : aucun PC de l'ESSAI n'a de carte graphique, et l'école ne peut pas modifier elle-même ses PC ni son matériel, même la mémoire. Ces changements passent par l'université.

### L'existant

- **Les outils à la portée des élèves.** ChatGPT, Gemini Notebook, YouTube et les groupes de promotion, où circulent des cours, des TD corrigés et d'anciens examens, éparpillés et non vérifiés. ChatGPT Plus coûte 20 \$ par mois, soit environ 59 DT (OpenAI, 2026a). ELM, la bibliothèque virtuelle du ministère, est gratuite. Aucun de ces outils ne connaît les contenus propres à l'ESSAI. Les usages réels des élèves restent à confirmer par un questionnaire.
- **Le prototype de décembre 2026.** Pour la séance du 7 décembre 2026, l'équipe a construit un prototype sur cinq matières : Analyse des données (1A), Data Mining (2A), ML/DL, IA (NLP) et LLM (3A). Son graphe relie 265 concepts aux pages des cours, des TD et des articles, avec 52 ponts entre matières. L'utilisateur peut explorer le graphe, poser une question et ouvrir chaque citation de la réponse à la bonne page du PDF, suivre un parcours de révision ou préparer la lecture d'un article. Les réponses sont calculées en local, sans cloud. Pour le prototype, le graphe a été construit avec un agent en ligne ; la version de l'école fera tout sur son serveur local. Le prototype ne prépare pas encore le prompt pour l'IA de l'utilisateur. Il sert de point de départ à la version 1 (lot L2).

### La définition du produit

ESSAI Research Studio est un assistant de recherche documentaire réservé aux élèves et aux enseignants de l'ESSAI. Un **graphe de connaissances** (une carte qui relie les notions entre elles et aux documents qui les traitent) relie trois couches de contenus : (1) les cours et les TD, avec leurs corrigés ; (2) les livres de la bibliothèque, les PFE et les PFA ; (3) les articles scientifiques. Un système RAG (l'IA cherche d'abord dans les documents, puis répond) et un LLM hébergé sur un serveur local de l'école s'appuient sur ce graphe.

Research Studio est le complément de ChatGPT, Claude et Gemini : il ne remplace pas l'IA que l'utilisateur emploie déjà, il lui apporte le contexte de l'ESSAI. L'outil prépare le **prompt**, c'est-à-dire la consigne donnée à l'IA ; l'utilisateur le pose à l'IA de son choix, puis vérifie la réponse dans le passage exact indiqué. La réponse directe en local reste possible. Une règle encadre ce fonctionnement : **le prompt sort, les documents restent**. ELM, la bibliothèque virtuelle du ministère, reste un concurrent, sans coopération.

### Les parties prenantes

| Partie prenante | Rôle dans le projet | Pouvoir ou attente |
|:----------|:--------------------|:------------|
| Élèves de 1A, 2A et 3A | Utilisateurs ; priorité aux 3A et à leur PFE | Libres de ne pas utiliser l'outil |
| Enseignants | Utilisateurs et seuls fournisseurs des cours et des TD | Accord écrit requis par module |
| Direction de l'ESSAI | Décide de l'hébergement, du serveur (option A ou B), de son financement et des accès | Un refus arrête le projet |
| Service informatique | Installe le serveur, gère les sauvegardes et les accès | Partenaire technique |
| Bibliothèque | Fournit les livres et les PFE de référence | Partenaire de la documentation |
| Diplômés (alumni) | Conseillent les étudiants, hors de la plateforme | Profil affiché avec leur accord |
| ASIA | Financeur proposé par l'équipe pour l'achat du serveur ; rien n'est encore accordé | Ne posséderait ni le matériel ni la solution |
| Université de Carthage | Gère les changements de matériel ; autre financeur possible du serveur | Financement possible, au choix de la direction |
| Ministère, UVT et INPDP | Charte de l'IA, déclaration des traitements de données | Conformité exigée |

## II. Objectif principal du projet

### L'expression du besoin

Le besoin est exprimé par trois questions (figure 1).

| Question | Réponse |
|:----------|:--------------------------------|
| À qui le produit rend-il service ? | Aux élèves (1A, 2A et 3A) et aux enseignants de l'ESSAI |
| Sur quoi agit-il ? | Sur les questions qu'ils posent à l'IA, et sur les sources de l'ESSAI : cours et TD corrigés, livres, PFE et PFA, articles |
| Dans quel but ? | Poser la bonne question à l'IA de son choix, puis vérifier la réponse dans la bonne source, sans faire sortir les documents de l'école |

![Figure 1 : L'expression du besoin (« bête à cornes »)](figures/cdc_bete_a_cornes.png)

### La validation du besoin

| Question | Réponse |
|:----------|:--------------------------------|
| Pourquoi ce besoin existe-t-il ? | Les étudiants utilisent déjà l'IA pour leurs études, mais ses sources ne sont pas toujours fiables ni cohérentes avec les cours de l'ESSAI. Les documents de l'école sont éparpillés, et la charte de l'UVT demande des sources vérifiées. |
| Qu'est-ce qui pourrait le faire évoluer ? | Des IA générales qui citent mieux leurs sources, comme Gemini Notebook ; une plateforme d'IA de l'université ; de nouvelles règles sur l'IA ou sur les données personnelles. |
| Qu'est-ce qui pourrait le faire disparaître ? | Une IA qui connaîtrait les contenus propres à l'ESSAI. C'est impossible sans l'accord de l'école, de ses enseignants et de ses diplômés : O3 (barrière à l'entrée en notre faveur). |
| Conclusion | Le besoin est jugé stable. Il reste à le confirmer par le questionnaire aux élèves et par les entretiens avec les enseignants. |

### L'objectif principal

> **Permettre à chaque élève et à chaque enseignant de l'ESSAI de poser la bonne question à l'IA de son choix, puis de vérifier la réponse dans la bonne source de l'école, d'ici juin 2028.**

Cet objectif traduit la mission : « Nous réunissons, relions et gardons le savoir de l'ESSAI, pour que chaque étudiant et chaque enseignant pose la bonne question à l'IA de son choix, puis trouve la bonne source, et la bonne personne. » Il se décline en trois objectifs stratégiques.

| Objectif stratégique | Cible de juin 2028 |
|:--------------|:--------------------------|
| OS1 (réunir et relier les savoirs) | Dix modules utiles aux PFE, chacun relié à au moins un livre, un PFE et un article, avec l'accord des enseignants |
| OS2 (trouver la bonne source) | Au moins neuf réponses sur dix étayées par la bonne source |
| OS3 (garder et transmettre le savoir) | Une relève formée, qui a préparé seule les quatre derniers modules |

Le projet n'a qu'une dépense : l'achat du serveur. L'équipe propose l'option A, à 9 000 DT ; la direction de l'ESSAI choisira entre l'option A et l'option B, à 31 913 DT. Le financement n'est pas encore accordé : l'équipe propose l'ASIA, et la direction choisira de s'adresser à l'ASIA ou à l'Université de Carthage. Dans tous les cas, le matériel et la solution restent la propriété de l'ESSAI.

## III. Périmètre du projet

### 1. Fonctionnalités incluses

| N° | Fonctionnalité | Pour qui |
|:---|:------------------------------|:----------|
| 1 | Se connecter avec l'adresse institutionnelle (@essai.ucar.tn) et donner deux accords séparés : le stockage à l'école, obligatoire, et l'usage pour améliorer le modèle, facultatif | Élèves et enseignants |
| 2 | Préparer un prompt qui donne à l'IA le contexte de l'ESSAI : niveau, notions, méthode du cours et passages où lire | Élèves et enseignants |
| 3 | Vérifier une réponse dans le passage exact : module, chapitre, page ou article | Élèves et enseignants |
| 4 | Obtenir une réponse directe en local, avec ses citations | Élèves et enseignants |
| 5 | Explorer les notions et leurs liens entre matières, suivre un parcours de révision, préparer la lecture d'un article | Élèves et enseignants |
| 6 | Obtenir le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté | Élèves |
| 7 | Explorer un article scientifique, faire une recherche sur un sujet dans les livres, les PFE et les articles de l'ESSAI, par exemple pour encadrer un PFE | Enseignants |
| 8 | Ajouter ou mettre à jour un module autorisé : accord écrit de l'enseignant, supports, renvois vers un livre, un PFE et un article | Équipe, puis relève |
| 9 | Tester chaque version sur un jeu de questions et garder une fiche de test | Équipe, puis relève |
| 10 | Gérer les comptes, les accès et les sauvegardes | Service informatique |

### 2. Fonctionnalités hors périmètre

| Hors périmètre | Pourquoi |
|:--------------|:--------------------------|
| Mise en relation avec les alumni (mentorat, stages, recrutement) | Elle relève d'un autre sujet du cahier des charges du cours : ESSAI Connect. |
| Envoi direct d'un prompt ou d'un document à une IA externe | L'utilisateur pose lui-même le prompt à l'IA de son choix ; aucun document ne quitte l'école. |
| Hébergement de l'outil, pour ses utilisateurs, dans un cloud ou sur le PC d'un membre de l'équipe | Les données restent sur le serveur local de l'ESSAI. Avant mai 2027, les PC de l'équipe servent seulement à construire l'outil, avec des documents publics. |
| Ouverture à d'autres écoles | Research Studio ne s'ouvrira jamais à d'autres écoles. Plus tard, l'Université de Carthage pourrait reprendre le concept dans ses autres écoles, chacune avec son propre serveur local et ses propres données. |
| Usage non académique, comptes hors @essai.ucar.tn | L'outil sert seulement les élèves et les enseignants de l'ESSAI. |
| Abonnement ou paiement par élève | L'outil reste gratuit pour ses utilisateurs. |
| Coopération avec ELM | ELM reste un concurrent. |
| Installation ou modification sur les PC de l'école | L'ESSAI ne peut pas modifier ses PC : l'outil s'utilise depuis un navigateur. |
| Les modules utiles aux PFE au-delà des dix visés | La relève pourra les ajouter après juin 2028. |

## IV. Description pré-fonctionnelle des besoins et choix techniques

### 1. Identification des acteurs

| Acteur | Type | Rôle dans Research Studio |
|:----------|:----------|:------------------------------|
| Élève (1A, 2A, 3A) | Acteur principal | Prépare des prompts, vérifie des réponses, demande une réponse en local, explore le graphe ; priorité aux 3A qui préparent leur PFE |
| Enseignant | Acteur principal | Mêmes usages, plus la recherche dans les articles, les livres et les PFE, par exemple pour encadrer un PFE ; donne son accord écrit pour ses supports |
| Équipe projet, puis relève | Acteur secondaire | Ajoute et met à jour les modules autorisés ; teste chaque version |
| Administrateur (service informatique) | Acteur secondaire | Gère le serveur, les comptes, les accès et les sauvegardes |

Les autres parties prenantes n'utilisent pas l'outil directement. La direction décide, y compris à qui demander le financement du serveur, et les diplômés n'apparaissent que par leur profil, avec leur accord. L'IA de l'utilisateur reste hors du système : l'utilisateur lui pose lui-même le prompt.

La figure 2 montre Research Studio dans son environnement (diagramme « pieuvre »). Chaque trait relie le produit aux éléments pour lesquels il doit rendre un service (FP) ou respecter une contrainte (FC).

![Figure 2 : Research Studio dans son environnement (diagramme « pieuvre »)](figures/cdc_pieuvre.png)

### 2. Identification des besoins fonctionnels

Les besoins fonctionnels sont exprimés en fonctions principales (FP). Chacune a son critère d'appréciation, son niveau et sa flexibilité, notée de 0 à 3.

| Repère | Fonction de service | Critère d'appréciation | Niveau | Flex. |
|:---|:--------------|:-----------|:-----------|:---|
| FP1 | Permettre à l'élève ou à l'enseignant de préparer, à partir des sources de l'ESSAI, la question qu'il pose à l'IA de son choix | Apport du prompt : réponses d'une même IA gratuite, avec et sans le prompt, jugées à l'aveugle sur vingt questions | Au moins 15 réponses meilleures sur 20 (pilote, juin 2027) | 1 |
| | | Contenu du prompt | Niveau de l'élève, notions et méthode du cours, passages où lire : 4 éléments sur 4 *(proposé)* | 1 |
| | | Effort pour obtenir le prompt | 3 actions au plus *(proposé)* | 2 |
| FP2 | Permettre à l'utilisateur de vérifier une réponse dans le passage exact d'une source de l'ESSAI | Taux de sources justes : réponses dont le passage cité étaye la réponse, sur les questions testées ; une question sans réponse compte comme un échec | 34 sur 40 (85 %) en février 2028 ; 54 sur 60 (90 %) en mai 2028 | 1 |
| | | Ouverture du passage cité | Le document s'ouvre à la page citée, pour chaque citation *(proposé)* | 1 |
| FP3 | Permettre à l'utilisateur d'obtenir, s'il le préfère, une réponse directe en local, avec ses citations | Questions sans réponse dans les sources de l'ESSAI | Refusées, sans source inventée, dans tous les cas *(proposé)* | 0 |
| | | Réponses étayées par la bonne source | Mêmes seuils que FP2 | 1 |
| FP4 | Permettre à l'utilisateur d'explorer les notions du cours, leurs liens entre matières et les documents qui les traitent | Modules complets : accord de l'enseignant et renvois vérifiés vers un livre, un PFE et un article | 2 modules en juin 2027, 6 en janvier 2028, 10 en avril 2028 ; au moins 3 renvois vérifiés par module | 1 |
| FP5 | Permettre à l'élève d'obtenir le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté | Profils affichés avec l'accord écrit du diplômé | Tous | 0 |
| FP6 | Permettre à l'équipe, puis à la relève, d'ajouter et de mettre à jour un module autorisé | Temps de préparation d'un module | Environ 12 heures (estimation, à revoir après le pilote) | 2 |
| | | Autonomie de la relève | 4 modules préparés seule en avril 2028 | 1 |

### 3. Règles métier

| Repère | Règle |
|:---|:------------------------------------|
| RM1 | **Le prompt sort, les documents restent.** Seul le prompt quitte le serveur de l'école, vers l'IA choisie par l'utilisateur. |
| RM2 | Un prompt ne contient jamais le texte d'un document ni le nom d'une personne. |
| RM3 | Pour un livre ou un article, le prompt cite le titre et le chapitre. Si l'IA ne les trouve pas, il lui demande de chercher les mêmes notions, méthodes et solutions dans des sources semblables, et de dire lesquelles. |
| RM4 | Pour un cours ou un TD corrigé, le prompt indique le chapitre à joindre. L'utilisateur joint lui-même le fichier seulement si l'enseignant l'a accepté ; sinon, il lit le passage dans Research Studio ou demande la réponse en local. |
| RM5 | Un PFE ou un PFA ne quitte jamais Research Studio. Le prompt peut en résumer une méthode ou une idée, sans son titre ni le nom de son auteur, et demande à l'IA de la discuter sans la tenir pour une vérité. |
| RM6 | Un module n'entre dans Research Studio qu'avec l'accord écrit et daté de son enseignant. Cet accord liste les supports autorisés et dit s'ils peuvent être joints à une IA. |
| RM7 | Avant la première utilisation, l'utilisateur donne deux accords séparés : le stockage à l'école, obligatoire, et l'usage pour améliorer le modèle, facultatif. |
| RM8 | L'accès est réservé aux élèves (1A, 2A et 3A) et aux enseignants de l'ESSAI, par leur adresse @essai.ucar.tn, pour un usage académique : environ 180 comptes. |
| RM9 | Un diplômé n'apparaît qu'avec son accord : l'outil propose le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté. |
| RM10 | Si aucune source de l'ESSAI ne répond à la question, l'outil le dit : il n'invente ni source ni passage. |

### 4. Exigences non fonctionnelles

Les exigences non fonctionnelles sont exprimées en fonctions contraintes (FC) : toute solution doit les respecter.

| Repère | Fonction contrainte | Critère d'appréciation | Niveau | Flex. |
|:---|:--------------|:-----------|:-----------|:---|
| FC1 | Garder les documents et les données sur le serveur local de l'ESSAI, jamais dans un cloud | Documents ou données personnelles stockés hors de l'école | Aucun | 0 |
| FC2 | Réserver l'accès aux élèves et aux enseignants de l'ESSAI | Comptes hors @essai.ucar.tn ; nombre de comptes à servir | Aucun ; environ 180 comptes | 0 |
| FC3 | Respecter la loi sur les données personnelles (loi organique n° 2004-63), le droit d'auteur et la charte de l'IA de l'UVT | Supports chargés avec l'accord écrit de leur auteur ; déclaration à l'INPDP, faite par l'ESSAI | Tous ; avant l'ouverture aux élèves *(proposé)* | 0 |
| FC4 | Ne faire sortir dans un prompt ni texte de document ni nom de personne | Prompts conformes, relus pendant le pilote | 20 sur 20 | 0 |
| FC5 | Fonctionner sur le serveur choisi par la direction, dans son budget | Coût d'achat total, imprévus compris ; mémoire de la carte graphique | Option A, proposée par l'équipe : 9 000 DT au plus, 16 Go ; option B : 31 913 DT au plus, 32 Go | 0 |
| FC6 | Répondre dans un temps acceptable aux heures chargées | Temps d'une réponse complète, avec une dizaine de questions en même temps (hypothèse) | 30 secondes au plus *(proposé)*, mesuré pendant l'essai en salle de juin 2027 ; sinon, un modèle plus petit | 2 |
| FC7 | Pouvoir être repris par la relève après juin 2028 | Volontaires formés ; guide de méthode et accès remis | Au moins 2 volontaires (4 visés), autonomes en février 2028 ; passation en juin 2028 | 1 |
| FC8 | Protéger les documents contre la perte et les coupures de courant | Copie hors du serveur ; protection électrique | Sauvegarde sur un disque externe de 2 To, chaque semaine *(proposé)* ; onduleur de 1 500 VA | 1 |
| FC9 | Ne demander aucune installation ni modification sur les PC de l'école | Logiciel à installer sur un PC de l'école | Aucun : accès par un navigateur | 0 |

Le budget ne compte que l'achat du serveur, ni l'électricité ni les activités : les élèves de l'équipe et de la relève sont des volontaires.

### 5. Choix techniques (Front, Back, BDD)

La norme demande d'exprimer le besoin sans imposer de solution. Les choix ci-dessous ne font donc pas partie de l'expression du besoin : ils décrivent la solution retenue par le maître d'œuvre, reprise du prototype de décembre 2026. Une autre solution reste acceptable si elle satisfait les mêmes fonctions et contraintes.

| Domaine | Choix retenu | Raison |
|:----------|:--------------------|:--------------|
| Interface (front-end) | Application web en HTML, CSS et JavaScript ; affichage du graphe avec la bibliothèque vis-network ; lecteur PDF qui ouvre la page citée | S'utilise depuis un navigateur, sans installation sur les PC de l'école : FC9 (aucune installation) |
| Serveur d'application (back-end) | Python et FastAPI, qui fournit l'API web, c'est-à-dire les adresses que la page appelle | Un seul langage pour l'IA et le web ; déjà testé dans le prototype (55 tests automatiques réussis) |
| Données (BDD) | Graphe de connaissances en fichiers JSONL (concepts et relations), selon un contrat de format ; SQLite pour les passages, leurs pages et la recherche par mots-clés (FTS5) ; vecteurs NumPy pour la recherche par le sens ; PDF gardés sur le disque du serveur | Simple, sans serveur de base de données à administrer ; facile à sauvegarder, FC8 (sauvegardes), et à reprendre, FC7 (relève) |
| Extraction du texte | PyMuPDF, page par page | Garder le numéro de page de chaque passage : FP2 (vérifier dans le passage exact) |
| Modèles d'IA | Modèles ouverts servis en local par Ollama : gpt-oss 20B, modèle ouvert d'OpenAI (OpenAI, 2025), pour les réponses ; Gemma au choix ; bge-m3 pour les vecteurs | Gratuits et sans abonnement : O4 (modèles d'IA ouverts et gratuits) ; les données restent sur place : FC1 (serveur local) |
| Recherche des passages | Hybride : les pages citées par le graphe d'abord, puis les mots-clés et le sens de la question | Retrouve aussi les sigles rares, que la recherche par le sens seule manquait dans le prototype |
| Matériel | Option A, proposée par l'équipe : Ryzen 7 5800X, RTX 5060 Ti 16 Go, 64 Go de mémoire vive, SSD de 1 To et de 2 To. Option B : Ryzen 7 9700X, RTX 5090 32 Go, 64 Go de mémoire vive DDR5, SSD de 2 To. Pour les deux : onduleur de 1 500 VA, à vérifier pour B, et disque externe de 2 To. La direction choisit l'option. | Option A à 9 000 DT, qui suffit en principe ; option B à 31 913 DT : FC5 (budget du serveur) ; le prototype tourne déjà sur une carte de 12 Go |
| Accès | Comptes par l'adresse @essai.ucar.tn, organisés avec le service informatique ; accès depuis l'extérieur de l'école à vérifier avec lui | FC2 (accès réservé) |
| Construction du graphe | Sur le serveur local, avec un modèle local | FC1 (serveur local) ; le prototype avait utilisé un agent en ligne |

## V. Délais de livraison

### 1. Planning prévisionnel

Jusqu'en mai 2027, l'outil se construit sur les PC de l'équipe, avec des documents publics seulement. Le serveur est commandé du 3 au 7 mai 2027 et installé du 10 au 14 mai. Les tests ont lieu après les examens du semestre 2, du 21 juin au 2 juillet 2027. Le PFE de l'équipe commence en février 2028 : la relève travaille alors seule, contrôlée à distance par l'équipe.

| Lot | Période | Livrable | Objectifs opérationnels |
|:---|:----------|:--------------------|:--------------|
| L0 | Décembre 2026 | Prototype sur cinq matières, présenté le 7 décembre 2026 (réalisé) | |
| L1 | 11 au 29 janvier 2027 | Dossiers des deux modules pilotes, avec l'accord daté des enseignants | OP1.1.1 (dossiers des modules pilotes) |
| L2 | Février à avril 2027 | Version 1 sur les PC de l'équipe, avec des documents publics seulement, dont la préparation du prompt | |
| L3 | 5 au 16 avril 2027 | Dossier d'hébergement de trois pages (coût des options A et B, sécurité, accords) et demande de financement, à l'ASIA ou à l'Université de Carthage, selon le choix de la direction | OP1.2.3 (dossier d'hébergement) |
| L4 | 12 au 30 avril 2027 | Vingt questions d'élèves, chacune avec son passage vérifié par l'enseignant | OP2.1.1 (vingt questions vérifiées) |
| L5 | 3 au 14 mai 2027 | Serveur de l'option choisie par la direction, commandé du 3 au 7 mai et installé à l'ESSAI du 10 au 14 mai, avec onduleur et sauvegarde | |
| L6 | 17 au 28 mai 2027 | Pilote consultable : deux modules et six renvois vérifiés ; vingt élèves volontaires recrutés | OP1.1.2 (pilote consultable), OP2.3.1 (vingt volontaires) |
| L7 | 21 juin au 2 juillet 2027 | Tests du pilote : score sur vingt questions, test avec et sans le prompt, essai par vingt élèves avec test de charge | OP2.1.2 (score du pilote), OP2.1.3 (test du prompt), OP2.3.2 (essai par les élèves) |
| L8 | 11 au 29 octobre 2027 | Au moins deux volontaires de la relève confirmés | OP3.1.1 (volontaires confirmés) |
| L9 | 1er au 26 novembre 2027 | Quatre modules de plus, avec au moins douze renvois | OP1.2.1 (quatre modules de plus) |
| L10 | 6 au 17 décembre 2027 | Relève formée | OP3.1.2 (formation de la relève) |
| L11 | 17 au 28 janvier 2028 | Six modules consultables sur le serveur | OP1.2.2 (recherche sur le serveur) |
| L12 | 7 au 18 février 2028 | Test de février : au moins 34 sources justes sur 40 | OP2.2.2 (test de février) |
| L13 | 21 février au 21 avril 2028 | Dix modules, dont les quatre derniers préparés par la relève | OP3.2.1 (accès et accords de la relève), OP3.2.2 (modules de la relève) |
| L14 | 15 au 26 mai 2028 | Test de mai : au moins 54 sources justes sur 60 | OP2.2.3 (test de mai) |
| L15 | Juin 2028 | Passation : dossiers, fiches de test, guide de méthode et accès remis à la relève | |

Trois décisions jalonnent ce planning : le serveur et son financement, quand la direction choisit l'option (A, proposée par l'équipe, ou B) et le financeur (l'ASIA, proposée par l'équipe, ou l'Université de Carthage), avec une réponse attendue avant le 30 avril 2027 ; le bilan du pilote, début juillet 2027, avant de passer à six modules ; le nombre de volontaires de la relève, fin octobre 2027.

![Figure 3 : Calendrier d'ensemble, de décembre 2026 à juin 2028](figures/cdc_planning.png)

## VI. Modalités d'inspection

### 1. Modalités d'inspection et de validation

Chaque livrable est d'abord inspecté : on vérifie qu'il respecte ce cahier des charges. Il est ensuite validé, c'est-à-dire accepté. Chaque validation est notée dans un procès-verbal (PV) daté et signé.

| Inspection | Quand | Qui | Méthode | Critère d'acceptation |
|:----------|:----------|:----------|:--------------|:--------------|
| Accord des enseignants | À chaque module | Rôle documentation | Fiche d'accord signée et datée | Tous les supports chargés ont un accord : FC3 (lois et charte) |
| Test de chaque version | 5 jours ouvrés après chaque version | Rôle qualité, puis relève | Même jeu de questions ; fiche datée avec la version, les questions et le score | Seuil du moment atteint : OP2.2.1 (test de chaque version) |
| Taux de sources justes | Fin juin 2027, février et mai 2028 | Rôle qualité ; les enseignants vérifient les passages de référence | Passage cité comparé au passage de référence | Première mesure sur 20 questions, puis 34 sur 40 et 54 sur 60 : FP2 (vérifier dans le passage exact) |
| Apport du prompt | 21 juin au 2 juillet 2027 | Rôle qualité ; un autre membre juge à l'aveugle | Même IA gratuite, avec puis sans le prompt | Au moins 15 réponses meilleures sur 20 : FP1 (préparer la question) |
| Conformité des prompts | Pendant le pilote | Rôle qualité | Relecture des vingt prompts | Aucun texte de document ni nom de personne : FC4 (rien ne sort) |
| Essai par les élèves et test de charge | 21 juin au 2 juillet 2027 | Rôles qualité et technique | Vingt élèves en salle posent leurs questions en même temps ; questionnaire | Temps de réponse : FC6 (heures chargées) ; synthèse d'une page |
| Recherche sur le serveur | 17 au 28 janvier 2028 | Rôle technique, avec le service informatique | Une recherche par module | 6 recherches réussies sur 6 |
| Autonomie de la relève | Avril 2028 | Rôle documentation | Contrôle des quatre dossiers de la relève | 4 modules et au moins 12 renvois : FP6 (ajouter un module) |
| Passation | Juin 2028 | Équipe, relève et service informatique | Remise des dossiers, des fiches de test, du guide et des accès | PV de passation signé |

Trois validations engagent le projet : le dossier d'hébergement, validé par la direction et le service informatique (avril 2027) ; le bilan du pilote, validé par l'équipe et les enseignants des deux modules (début juillet 2027) ; la passation, validée par l'équipe, la relève et le service informatique (juin 2028).

| Signal d'alerte | Contrôle | Réponse prévue |
|:--------------|:----------|:--------------------|
| Le financeur choisi par la direction refuse | 30 avril 2027 | Proposer de solliciter l'autre financeur (ASIA ou Université de Carthage), puis un don de matériel |
| Un enseignant refuse son accord | À chaque demande | Choisir un autre module utile aux PFE, pour garder le même nombre |
| Pilote décevant : loin des 85 % visés en février 2028, moins de 15 sur 20 au test du prompt, ou avis négatif | 2 juillet 2027 | Classer les erreurs (document manquant, mauvais passage, réponse fausse) et les corriger avant novembre ; si le prompt aide peu, revoir son contenu avec les enseignants |
| Moins de 34 sur 40 en février 2028 | 18 février 2028 | La relève corrige les causes avant le test de mai, aidée à distance |

## VII. Modélisation UML

### 1. Diagramme de cas d'utilisation

La figure 4 présente les cas d'utilisation (UC) de Research Studio. Un cas d'utilisation décrit un service que le système rend à un acteur. « include » signifie qu'un cas en utilise toujours un autre ; « extend », qu'il peut en ajouter un autre, au choix de l'utilisateur.

![Figure 4 : Diagramme de cas d'utilisation de Research Studio](figures/cdc_cas_utilisation.png)

| Cas d'utilisation | Acteurs | Fonctions et règles liées |
|:--------------|:----------|:--------------|
| UC1 · Se connecter et donner ses accords | Élève, enseignant | FC2 (accès réservé), RM7 (deux accords) |
| UC2 · Préparer un prompt | Élève, enseignant | FP1 (préparer la question) |
| UC3 · Vérifier dans la source | Élève, enseignant | FP2 (vérifier dans le passage exact) |
| UC4 · Obtenir une réponse en local | Élève, enseignant | FP3 (réponse en local) |
| UC5 · Explorer le graphe et les parcours | Élève, enseignant | FP4 (explorer les notions) |
| UC6 · Obtenir le contact d'un diplômé expert | Élève, par extension de UC2 | FP5 (diplômé expert), RM9 (accord du diplômé) |
| UC7 · Explorer un article et faire une recherche | Enseignant | FP4 (explorer les notions), FP2 (vérifier dans le passage exact) |
| UC8 · Ajouter ou mettre à jour un module | Équipe, puis relève | FP6 (ajouter un module), RM6 (accord écrit) |
| UC9 · Tester une version | Équipe, puis relève | FP2 (vérifier dans le passage exact), OP2.2.1 (test de chaque version) |
| UC10 · Gérer les comptes et les sauvegardes | Administrateur | FC2 (accès réservé), FC8 (sauvegardes) |
| UC11 · Rechercher les passages | Inclus dans UC2 et UC4 | FP2 (vérifier dans le passage exact) |

### 2. Description d'un cas d'utilisation : UC2 · Préparer un prompt

**Acteur principal :** élève (ou enseignant).

**Objectif :** obtenir une consigne qui donne à l'IA de son choix le contexte de l'ESSAI, et la liste des passages à lire pour vérifier la réponse.

**Préconditions :** l'utilisateur est connecté avec son adresse @essai.ucar.tn et a donné l'accord de stockage (UC1). Le module concerné est autorisé par son enseignant (RM6).

**Déclencheur :** l'utilisateur saisit une question.

**Scénario nominal :**

1. L'utilisateur saisit sa question et, s'il le veut, choisit le module.
2. Le système repère dans le graphe les notions de la question.
3. Le système recherche les passages qui traitent ces notions dans les supports autorisés (UC11).
4. Le système rédige le prompt : le niveau de l'utilisateur, les notions et la méthode du cours, et les passages où lire, selon le type de source (RM3 à RM5).
5. Le système vérifie que le prompt ne contient ni texte de document ni nom de personne (RM2).
6. Le système affiche le prompt, prêt à copier, et la liste des passages : module, chapitre, page ou article.
7. L'utilisateur copie le prompt et le pose à l'IA de son choix, hors de Research Studio.
8. L'utilisateur revient vérifier la réponse dans les passages indiqués (UC3).

**Scénarios alternatifs :**

- **A1, à l'étape 3 :** aucune source de l'ESSAI ne traite la question. Le système le dit et propose de reformuler ; il n'invente aucune source (RM10).
- **A2, à l'étape 4 :** le cours ne peut pas être joint à une IA. Le prompt demande de lire le passage dans Research Studio (RM4).
- **A3, à l'étape 6 :** l'utilisateur préfère une réponse en local. Le cas continue avec UC4.
- **A4, à l'étape 6 :** l'élève demande un contact. Le système propose le profil LinkedIn et l'email d'un diplômé expert du domaine qui a accepté d'être contacté (UC6).

**Exceptions :**

- **E1, à l'étape 1 :** la question n'a pas de lien avec les études. Le système rappelle que l'outil est réservé à un usage académique (RM8).
- **E2, à l'étape 5 :** le contrôle trouve un texte de document ou un nom de personne. Le système le retire avant d'afficher le prompt (RM2).
- **E3, à toute étape :** le serveur ne répond pas. Le système affiche un message, et l'utilisateur réessaie plus tard.

**Postconditions :** le prompt et les passages sont affichés ; aucun document n'a quitté le serveur (RM1). Si l'utilisateur a donné l'accord facultatif, sa question est gardée pour améliorer le modèle (RM7).

**Fonctions liées :** FP1 (préparer la question), FC1 (serveur local), FC4 (rien ne sort dans le prompt).

## Références

- AFNOR. (2013). *NF EN 16271 : Management par la valeur. Expression fonctionnelle du besoin et cahier des charges fonctionnel. Exigences pour l'expression et la validation du besoin à satisfaire dans le processus d'acquisition ou d'obtention d'un produit*.
- ESSAI. (2026). *Cahier des charges : projet Management des organisations* [Document pédagogique].
- Équipe ESSAI Learning. (2026). Documents 03 à 10 (PESTEL, Porter, diagnostic interne, SWOT, vision et mission, objectifs, stratégie, plans et budget) et rapport de projet, décembre 2026.
- Équipe ESSAI Learning. (2026). Code du prototype de décembre 2026. <https://github.com/Mazzez/ESSAI_Research_Studio/tree/main/prototype>
- Loi organique n° 2004-63 du 27 juillet 2004 portant sur la protection des données à caractère personnel.
- Magesh, V., Surani, F., Dahl, M., Suzgun, M., Manning, C. D., & Ho, D. E. (2025). Hallucination-free? Assessing the reliability of leading AI legal research tools. *Journal of Empirical Legal Studies*.
- Medianet. (2026a). [Enquête de février 2026 sur l'usage de l'IA en Tunisie].
- OpenAI. (2025, 5 août). *Introducing gpt-oss*. <https://openai.com/index/introducing-gpt-oss/>
- OpenAI. (2026a, 16 janvier). *ChatGPT Go est maintenant offert à l'échelle mondiale*.
- Université Virtuelle de Tunis. (2025b). *Charte de bon usage de l'intelligence artificielle à l'université tunisienne* (version consolidée, décembre 2025).

## À retenir

- Ce cahier des charges suit le plan I à VII et la démarche de la norme NF EN 16271 : 6 fonctions principales (FP) et 9 fonctions contraintes (FC), chacune avec un critère, un niveau et une flexibilité de 0 à 3.
- Le cœur du besoin : poser la bonne question à l'IA de son choix, puis vérifier la réponse dans la bonne source, sans faire sortir les documents de l'école.
- Les choix techniques reprennent le prototype de décembre 2026, mais restent séparés de l'expression du besoin.
- Les niveaux marqués *(proposé)* sont à valider par l'équipe.
