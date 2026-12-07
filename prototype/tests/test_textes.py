"""Phase 2 : extraction et réparation du texte, découpage."""
from studio import textes
from studio.index import decouper, textes_document


def test_regle_accents():
    cas = {"d´ependance": "dépendance", "fac¸on": "façon", "le¸ con": "leçon",
           "DONN´EES": "DONNÉES", "Probl`emes": "Problèmes", "forˆets": "forêts",
           "connaˆıtre": "connaître", "na¨ıve": "naïve"}
    for brut, attendu in cas.items():
        assert textes.repare_accents(brut) == attendu
    # Chapeaux mathématiques et ^ ASCII laissés tels quels
    assert textes.repare_accents("ˆpmk = x^a") == "ˆpmk = x^a"


def test_accents_sur_pages_connues(g):
    """Polys Beamer compilés sans fontenc T1 : accents détachés à l'extraction brute."""
    d = textes_document(g, "document:course.data-mining.arbres-beamer-2020")
    assert "Arbres de décision" in d["pages"][0]
    assert "´" not in "".join(d["pages"])
    d = textes_document(g, "document:course.analyse-donnees.2-acp")
    assert "normée" in d["pages"][0] and "DONNÉES" in d["pages"][0]
    d = textes_document(g, "document:course.data-mining.rf-beamer-2017")
    assert "forêts" in d["pages"][0].lower() and "aléatoires" in d["pages"][0]


def test_pages_de_plan_repetees():
    plan = "Plan\n1 Introduction\n2 Méthode des k-means et variantes\n3 Classification hiérarchique"
    pages = ["Titre du cours, auteur", plan + "\n1 / 30", "contenu A " * 10, plan + "\n7 / 30",
             "contenu B " * 10]
    ign = textes.pages_a_ignorer(pages)
    assert ign == {3: "répétée"}


def test_diapositives_en_cascade():
    a = "Définition de l'inertie d'un nuage de points, premier point de la liste"
    pages = [a, a + "\nsecond point ajouté par la diapositive suivante"]
    assert textes.pages_a_ignorer(pages) == {0: "reprise par la suivante"}


def test_decoupage():
    texte = " ".join(f"Phrase numéro {i} du texte." for i in range(300))
    morceaux = decouper(texte)
    assert all(len(m) <= 1000 for m in morceaux)
    assert all(len(m) >= 600 for m in morceaux[:-1])
    for a, b in zip(morceaux, morceaux[1:]):  # chevauchement d'environ 150 caractères
        assert a[-100:].split(" ", 1)[1][:40] in b
    assert decouper("court") == []


def test_pptx_une_page_par_diapositive(g):
    for d in g.documents():
        if d["path"].endswith(".pptx"):
            t = textes_document(g, d["id"])
            assert len(t["pages"]) == d["pages"]
