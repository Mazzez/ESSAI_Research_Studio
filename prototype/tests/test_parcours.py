"""Phase 1 : parcours de révision et préparation d'un article."""
import pytest

from studio import config
from studio.parcours import aretes_ordre, parcours, preparer_article


def ids(p):
    return [e["id"] for e in p["etapes"]]


def test_parcours_acp(g):
    p = ids(parcours(g, "concept:acp"))
    assert "concept:valeurs-propres" in p
    assert "concept:matrice-de-variance" in p


def test_parcours_afc(g):
    assert "concept:acp" in ids(parcours(g, "concept:afc"))


def _respecte_ordre(g, liste):
    rang = {c: i for i, c in enumerate(liste)}
    fautes = [(a, b) for a, b, _ in aretes_ordre(g)
              if a in rang and b in rang and rang[a] > rang[b]]
    return fautes


@pytest.mark.parametrize("profondeur", [3])
def test_chaque_parcours_respecte_ordre(g, profondeur):
    for c in g.par_type["concept"]:
        p = parcours(g, c, profondeur)
        liste = ids(p) + [c]
        assert c not in ids(p)
        assert not _respecte_ordre(g, liste), c
        assert [e["id"] for gr in p["groupes"] for e in gr["etapes"]] == ids(p)
        assert all(e["niveau"] <= profondeur for e in p["etapes"])


def test_pages_de_revision(g):
    p = parcours(g, "concept:acp")
    for e in p["etapes"] + [p["cible"]]:
        if e["page"]:
            assert e["page"]["document"] in g.noeuds
            assert e["page"]["document"] not in config.DOCUMENTS_EXCLUS
            assert e["page"]["url"].startswith("/docs/document:")
    assert p["cible"]["page"] and p["cible"]["page"]["page"]


def test_justification_presente(g):
    for e in parcours(g, "concept:acp")["etapes"]:
        assert e["justification"] and e["vers"]


def test_articles(g):
    arts = g.articles_avec_covers()
    assert arts
    for a in arts:
        r = preparer_article(g, a)
        assert r["concepts_cours"] or r["notions_nouvelles"]
        cours = [e["id"] for e in r["etapes"]]
        assert not _respecte_ordre(g, cours)
        for n in r["notions_nouvelles"]:
            assert not g.enseigne(n["id"])
            assert n["id"] not in cours


def test_concept_inconnu(g):
    with pytest.raises(KeyError):
        parcours(g, "concept:nexiste-pas")
    with pytest.raises(KeyError):
        preparer_article(g, "concept:acp")
