"""Réglages d'ESSAI Research Studio : chemins, modèles, exclusions.

Les chemins se règlent par variables d'environnement (utile pour les tests) :
STUDIO_DATA (dossier des données, hors git) et STUDIO_OLLAMA (URL d'Ollama).
"""
import os
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("STUDIO_DATA", RACINE / "data"))
CORPUS = DATA / "corpus"            # lien vers la version active : corpus-AAAAMMJJ-HHMM/
GRAPHE = CORPUS / "graph"
INDEX = DATA / "index"              # textes, vecteurs, métadonnées
CACHE = DATA / "cache"              # réponses enregistrées pour la démo
JOURNAL = DATA / "journal.jsonl"    # questions et réponses de la séance
STATIC = RACINE / "static"

HOTE = "127.0.0.1"
PORT = 8100

OLLAMA = os.environ.get("STUDIO_OLLAMA", "http://127.0.0.1:11434")
# Modèle de réponse par défaut (une clé de MODELES_CHAT). Pour revenir à Gemma : "gemma4-16k".
MODELE_CHAT = "gpt-oss-32k"

# Modèles proposés dans l'onglet Question. On n'envoie jamais de num_ctx : un autre que celui
# de la variante ferait recharger le modèle. « think » : niveau de réflexion (gpt-oss) ou False
# (Gemma). Le texte de la réflexion n'est ni affiché ni enregistré.
MODELES_CHAT: dict[str, dict] = {
    # contexte 32k, 11 Go, 11 %/89 % CPU/GPU. OpenAI conseille température 1,0 et top_p 1,0 ;
    # comparé le 2026-12-07 sur Q1 et Q5 de DEMO.md (2 essais chacun) : citations valides dans
    # les deux cas, 0,2 plus court, plus régulier et sans « [[n]] » ; 0,2 gardé.
    "gpt-oss-32k": {"libelle": "gpt-oss 20B", "think": "medium",
                    "options": {"temperature": 0.2}},
    # contexte 16k, 7,7 Go, 100 % GPU
    "gemma4-16k": {"libelle": "Gemma 4 12B", "think": False,
                   "options": {"temperature": 0.2}},
}

MODELE_EMBED = "bge-m3"             # indexation (passages, concepts) : variante GPU, ~1,2 Go
# Vecteur de la question : variante CPU (num_gpu 0), pour qu'Ollama ne décharge pas le modèle de
# réponse de la carte à chaque question. Mêmes vecteurs que bge-m3 (cosinus > 0,99999).
MODELE_EMBED_QUESTIONS = "bge-m3-cpu"

# Recherche des passages (étape 3 du § 6 du brief, après les pages citées par le graphe) :
# True = fusion par rang réciproque de 30 passages par mots-clés (BM25, FTS5) et de 30 par
# vecteurs ; False = vecteurs seuls, comme avant le 2026-12-07.
RECHERCHE_HYBRIDE = True

# Documents ni indexés ni affichés. Le graphe n'est pas modifié : l'appli les filtre.
# Vide depuis la décision du 2026-12-06 (soir) : les 4 livres de livres/ sont traités comme
# les autres documents, avec les titres du graphe. Pour exclure un document, ajouter son
# identifiant ici (et un motif de nom de fichier dans MOTIFS_EXCLUSION si besoin), puis
# relancer scripts/indexer.py, qui le retire de l'index.
DOCUMENTS_EXCLUS: frozenset[str] = frozenset()
MOTIFS_EXCLUSION: tuple[str, ...] = ()

# Libellés de remplacement, pour l'affichage et le tri seulement (le graphe ne change pas).
# Articles dont le libellé du graphe n'est qu'un nom de fichier (métadonnées PDF ou nom tronqué) ;
# titre et année relevés sur leurs premières pages. Signalé à l'équipe du graphe.
LIBELLES_REMPLACEMENT: dict[str, str] = {
    # graphe : « MainThesis.dvi » ; page 2 (fiche d'approbation) : thèse de Souptik Datta, 2008
    "document:article.data-mining.probabilistic-approximate-algo":
        "Probabilistic Approximate Algorithms for Distributed Data Mining in Peer-to-Peer Networks (2008)",
    # graphe : « 00001.tif » ; page 1 : thèse de Lu He ; « © Copyright by Lu He 2016 » (page 3)
    "document:article.ml-dl.the-acceleration-of-machine-le":
        "The Acceleration of Machine Learning and Deep Learning Algorithms with Parallel Architectures (2016)",
    # Décision du 2026-12-07 : 35 articles dont le libellé du graphe est leur nom de fichier coupé
    # à 30 caractères. Titre relevé sur la page indiquée, année quand elle y est sûre.
    # p. 1
    "document:article.data-mining.a-comparison-of-variant-method":
        'A Comparison of Variant Methods in Random Forest with Multicollinearity Data for Classification Prediction Modeling (2023)',
    # p. 1
    "document:article.data-mining.a-graph-based-approach-for-sem":
        'A Graph-Based Approach for Semantic Data Mining (2012)',
    # p. 1
    "document:article.data-mining.exploring-user-guided-external":
        'Exploring User-Guided External Source Mining on Complex Data: A Methodology and a Case Study (2007)',
    # p. 1
    "document:article.data-mining.integrity-verification-of-outs":
        'Integrity Verification of Outsourced Data Mining Computations (2015)',
    # p. 1
    "document:article.data-mining.medical-data-mining-by-using-m":
        'Medical Data Mining by Using MATLAB/SAS (2008)',
    # p. 3 (p. 1-2 : avis UMI)
    "document:article.data-mining.multivariate-decision-trees-fo":
        'Multivariate Decision Trees for Data Mining (1999)',
    # p. 1 ; le graphe indique 2005 (copyright UMI)
    "document:article.data-mining.multivariate-linear-and-nonlin":
        'Multivariate Linear and Nonlinear Decision Trees (2004)',
    # p. 1
    "document:article.data-mining.roughened-random-forests-for-b":
        'Roughened Random Forests for Binary Classification (2014)',
    # p. 1
    "document:article.data-mining.unsupervised-random-forests-an":
        'Unsupervised Random Forests and Target Outcome Relationship Exploration (2018)',
    # p. 3 (p. 1-2 : avis UMI)
    "document:article.data-mining.visualization-for-enhancing-th":
        'Visualization for Enhancing the Data Mining Process (2002)',
    # p. 1
    "document:article.llm.a-hybrid-rule-based-and-large":
        'A Hybrid Rule-Based and Large Language Model Framework for Extracting Acronym–Definition Pairs from Scientific Literature (2026)',
    # p. 1
    "document:article.llm.adversarially-robust-policy-aw":
        'Adversarially Robust Policy-Aware LLM-RAG Orchestration Framework (2026)',
    # p. 3 (p. 1-2 : avis UMI)
    "document:article.llm.design-and-analysis-of-efficie":
        'Design and Analysis of Efficient Reinforcement Learning Algorithms (1997)',
    # p. 1 (texte extrait abîmé, titre sans ambiguïté)
    "document:article.llm.economic-decision-making-with":
        'Economic Decision-Making with Large Language Model Advice: Empirical Evidence on Trust and Welfare (2026)',
    # p. 1
    "document:article.llm.gpu-accelerated-biased-random":
        'GPU-Accelerated Biased Random-Key Genetic Algorithms: Framework Optimization and LLM-Driven Configuration (2026)',
    # p. 1
    "document:article.llm.human-in-the-loop-methods-for":
        'Human-in-the-Loop Methods for Data-Driven and Reinforcement Learning Systems (2020)',
    # p. 1
    "document:article.llm.multi-agent-reinforcement-lear":
        'Multi-Agent Reinforcement Learning: Analysis and Application (2022)',
    # p. 1
    "document:article.llm.objective-approaches-in-a-subj":
        'Objective Approaches in a Subjective Medical World (2026)',
    # p. 1
    "document:article.llm.reinforcement-learning-without":
        'Reinforcement Learning Without Rewards (2010)',
    # p. 1
    "document:article.ml-dl.advancing-groundwater-modellin":
        'Advancing Groundwater Modelling Using Deep Learning Methods (2024)',
    # p. 1
    "document:article.ml-dl.advancing-segmentation-and-cla":
        'Advancing Segmentation and Classification Methods in Magnetic Resonance Imaging via Artificial Intelligence (2022)',
    # p. 1
    "document:article.ml-dl.assessing-k-nearest-neighbors":
        'Assessing K-Nearest Neighbors Imputation Methods for Missing Data: A Simulation Study (2025)',
    # p. 1 (résumé)
    "document:article.ml-dl.deployment-aware-deep-learning":
        'Deployment-Aware Deep Learning for Computer Vision: Efficient Architectures from 3D Segmentation to Mixed Reality (2026)',
    # p. 1
    "document:article.ml-dl.empowering-deep-learning-with":
        'Empowering Deep Learning with Graphs (2021)',
    # p. 2 (p. 1 vide)
    "document:article.ml-dl.improved-deep-learning-approac":
        'Improved Deep Learning Approaches for Medical Image Analysis (2021)',
    # p. 1 (page JSTOR)
    "document:article.ml-dl.institute-machinelearning-2023":
        'What Is Machine Learning? Aspen Institute, A.I. 101 (2023)',
    # p. 1
    "document:article.ml-dl.investigating-the-use-of-bayes":
        'Investigating the Use of Bayesian Networks for Small Dataset Problems (2018)',
    # p. 1
    "document:article.ml-dl.machine-learning-assisted-conv":
        'Machine Learning Assisted Convective Wall Heat Transfer Models for Fire Modeling Along Vertical Walls, Ceilings and Floors (2024)',
    # p. 1
    "document:article.ml-dl.machine-learning-for-multi-acc":
        'Machine Learning for Multi-Access Edge Computing and Autonomous Driving (2021)',
    # p. 1
    "document:article.ml-dl.machine-learning-in-data-drive":
        'Machine Learning in Data-Driven Research: Opportunities and Challenges (2023)',
    # p. 5 (p. 1 : approbation)
    "document:article.ml-dl.securing-machine-learning-mode":
        'Securing Machine Learning Models Through Feasible Guidelines and Metric-Based Boundaries (2022)',
    # p. 1
    "document:article.ml-dl.supervised-machine-learning-ap":
        'Supervised Machine Learning Approaches for Phylogenetic Analyses (2026)',
    # p. 2 ; le graphe indique 2023
    "document:article.ml-dl.systems-and-algorithms-for-eff":
        'Systems and Algorithms for Efficient, Secure and Private Machine Learning Inference (2024)',
    # p. 1
    "document:article.ml-dl.towards-better-interpretabilit":
        'Towards Better Interpretability of Machine Learning-Based Decision Support Systems (2020)',
    # p. 1
    "document:article.ml-dl.towards-deep-learning-system-a":
        'Towards Deep Learning System and Algorithm Co-Design (2022)',
    # Décision du 2026-12-07 (suite) : libellés égaux au nom de fichier non tronqué, remplacés
    # seulement si le titre de la première page diffère. Gardés tels quels, car identiques à leur
    # page de titre : Analyzing Random Forests, Pervasive Data Mining Engine, Deep Learning
    # Visualization, K-NEAREST NEIGHBOR RULES (casse seule différente).
    # p. 1 (fiche ProQuest ; année absente, non ajoutée)
    "document:article.data-mining.proquestdocuments-2026-12-05":
        'Research and Development of Service-Oriented Distributed Data Mining in Grid',
    # p. 1
    "document:article.llm.arithmetic-sampling-embedding":
        'Arithmetic Sampling Embedding: Rate-Optimal, Perfectly Secure, Error-Free LLM Steganography (2026)',
    # p. 1 (page JSTOR)
    "document:article.llm.wu-automationllm-2024":
        'Automation with an LLM. Enhancing IMF Economics Training: AI-Powered Analysis of Qualitative Learner Feedback (2024)',
    # p. 1
    "document:article.ml-dl.bankruptcy-prediction-a-frame":
        'Bankruptcy Prediction: A Framework Applying Machine Learning and Deep Learning Techniques (2021)',
}

# Formats lus. Les .epub et .azw3 sont ignorés ; les .pptx sont convertis en PDF
# (LibreOffice) pour s'ouvrir à la bonne diapositive dans le navigateur.
EXTENSIONS = (".pdf", ".pptx")
