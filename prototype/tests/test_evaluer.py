"""Outils de scripts/evaluer.py (sans modèle)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import evaluer  # noqa: E402
from studio import config  # noqa: E402


def test_premier_bon_rang_a_une_page_pres():
    att = [{"document": "d", "page": 10}]
    assert evaluer.premier_bon_rang([("x", 10), ("d", 11)], att) == 2
    assert evaluer.premier_bon_rang([("d", 12)], att) is None


def test_phrases_citees():
    r = "L'ACP réduit la dimension [1]. Elle diagonalise la matrice. [2]\n\nSources : [1], [3]"
    assert evaluer.phrases_citees(r) == [("L'ACP réduit la dimension [1].", [1]),
                                         ("Elle diagonalise la matrice [2].", [2])]


def test_questions(g):
    qs = evaluer.lire_questions(config.RACINE / "eval" / "questions.jsonl")
    types = [q["type"] for q in qs]
    assert len(qs) == 30 and types.count("hors-corpus") == 4 and types.count("demo") == 6
    assert types.count("concept-nomme") == types.count("concept-reformule") == 10
    for q in qs:
        if q["attendus"] != evaluer.HORS:
            assert q["attendus"] and all(a["document"] in g.noeuds for a in q["attendus"])
    json.dumps(qs)


def test_citations_en_fin_seulement():
    r = "L'inertie mesure la dispersion du nuage. Elle généralise la variance.\n\n[1] [2] [3]"
    assert evaluer.phrases_citees(r) == []
    assert [n for _, n in evaluer.phrases(r)] == [[], []]


def test_citation_apres_le_point():
    r = "Les centres sont choisis au hasard. [1] Chaque point va au centre le plus proche. [1, 2] Fin sans source ici."
    assert [n for _, n in evaluer.phrases(r)] == [[1], [1, 2], []]
