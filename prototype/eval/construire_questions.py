#!/usr/bin/env python3
"""Écrit eval/questions.jsonl : questions de l'évaluation et pages attendues (preuves du graphe actif).

Usage : .venv/bin/python eval/construire_questions.py
À relancer si le graphe change (les pages attendues en sont tirées ; les questions restent les mêmes).
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
sys.path.insert(0, str(RACINE / "scripts"))
from studio import config
from studio.graphe import Graphe
from evaluer import attendus_concepts, attendus_article
g = Graphe(config.GRAPHE)
Q = [  # (matière, concept, nommé ?, question)
 ("analyse-donnees", "concept:inertie", True, "Que mesure l'inertie d'un nuage de points ?"),
 ("analyse-donnees", "concept:tableau-disjonctif-complet", True, "Comment construit-on le tableau disjonctif complet ?"),
 ("analyse-donnees", "concept:choix-nombre-axes", False, "Combien d'axes faut-il garder dans une analyse factorielle, et selon quelles règles ?"),
 ("analyse-donnees", "concept:critere-agregation", False, "En classification hiérarchique, comment mesure-t-on l'écart entre deux groupes pour décider lesquels réunir ?"),
 ("data-mining", "concept:courbe-roc", True, "Que représente la courbe ROC d'un classifieur et comment lire son AUC ?"),
 ("data-mining", "concept:validation-croisee", True, "Comment fonctionne la validation croisée ?"),
 ("data-mining", "concept:bagging", False, "Pourquoi moyenner des modèles appris sur des tirages avec remise de l'échantillon réduit-il leur variance ?"),
 ("data-mining", "concept:svm", False, "Quel classifieur cherche la frontière linéaire la plus éloignée des points les plus proches des deux classes ?"),
 ("ml-dl", "concept:retropropagation", True, "Comment la rétropropagation du gradient calcule-t-elle les gradients d'un réseau de neurones ?"),
 ("ml-dl", "concept:batch-normalization", True, "À quoi sert la normalisation par lot (batch normalization) ?"),
 ("ml-dl", "concept:experience-replay", False, "Pourquoi un agent qui apprend avec un réseau de neurones conserve-t-il ses transitions passées pour les réutiliser au hasard ?"),
 ("ml-dl", "concept:gradient-evanescent", False, "Pourquoi les premières couches d'un réseau très profond apprennent-elles parfois à peine ?"),
 ("ai-nlp", "concept:entites-nommees", True, "Qu'est-ce que la reconnaissance d'entités nommées ?"),
 ("ai-nlp", "concept:representation-connaissances", True, "Pourquoi la représentation des connaissances est-elle utile pour répondre à des questions sur un texte ?"),
 ("ai-nlp", "concept:beam-search", False, "Comment un décodeur peut-il garder plusieurs hypothèses de phrase à chaque étape au lieu de choisir le mot le plus probable ?"),
 ("ai-nlp", "concept:tokenisation-sous-mots", False, "Comment découper un mot rare en morceaux plus fréquents avant de le donner à un modèle de langue ?"),
 ("llm", "concept:llm", True, "Qu'est-ce qu'un grand modèle de langage ?"),
 ("llm", "concept:attention-multi-tetes", True, "Pourquoi utiliser une attention multi-têtes plutôt qu'une seule attention ?"),
 ("llm", "concept:gpt", False, "Quel modèle génère du texte de gauche à droite en n'utilisant que la partie décodeur du Transformer ?"),
 ("llm", "concept:transformer", False, "Quelle architecture de traduction remplace entièrement la récurrence par des mécanismes d'attention ?"),
]
pptx = {d["id"] for d in g.documents() if d.get("path", "").lower().endswith(".pptx")}
lignes = []
for i, (m, c, nomme, q) in enumerate(Q, 1):
    lignes.append({"id": f"C{i:02d}", "type": "concept-nomme" if nomme else "concept-reformule", "matiere": f"subject:{m}",
                   "question": q, "concepts": [c], "document": None, "attendus": attendus_concepts(g, [c], pptx)})
# Concepts de départ des questions de DEMO.md (admissibles ; Q1 remplacée le 2026-12-07).
DEMO = {"Q1": ["concept:profils-lignes-colonnes", "concept:afc"], "Q2": ["concept:k-means"], "Q3": ["concept:erreur-oob", "concept:foret-aleatoire"], "Q4": ["concept:odds-ratio", "concept:regression-logistique"], "Q5": ["concept:on-policy", "concept:q-learning", "concept:sarsa"]}
bloc = re.search(r"```demo\n(.*?)```", (config.RACINE / "DEMO.md").read_text(encoding="utf-8"), re.S).group(1)
qs = [l.split(":", 1)[1].strip() for l in bloc.splitlines() if l.startswith("question:")]
qa = [l.split(":", 1)[1].strip() for l in bloc.splitlines() if l.startswith("question-article:")][0]
art = [l.split(":", 1)[1].strip() for l in bloc.splitlines() if l.startswith("article:")][0]
for k, q in enumerate(qs, 1):
    cs = DEMO[f"Q{k}"]
    lignes.append({"id": f"D{k}", "type": "demo", "matiere": None, "question": q, "concepts": cs, "document": None,
                   "attendus": attendus_concepts(g, cs, pptx)})
lignes.append({"id": "DA", "type": "demo", "matiere": None, "question": qa, "concepts": [], "document": art,
               "attendus": attendus_article(g, art)})
for k, q in enumerate(["Comment l'algorithme de consensus Raft élit-il un leader dans un système distribué ?",
                       "Comment écrire des règles iptables pour bloquer un port sous Linux ?",
                       "Quelles sont les étapes de la photosynthèse chez les plantes ?",
                       "Quelle est la recette traditionnelle du couscous tunisien ?"], 1):
    lignes.append({"id": f"H{k}", "type": "hors-corpus", "matiere": None, "question": q, "concepts": [], "document": None,
                   "attendus": "hors corpus"})
with open(config.RACINE / "eval/questions.jsonl", "w", encoding="utf-8") as f:
    for l in lignes: f.write(json.dumps(l, ensure_ascii=False) + "\n")
for l in lignes: print(l["id"], l["type"], len(l["attendus"]) if isinstance(l["attendus"], list) else l["attendus"], l["question"][:60])
