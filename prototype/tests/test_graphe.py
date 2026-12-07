"""Phase 1 : chargement du graphe, validateur du kit, exclusions."""
import json
import re
import subprocess
import sys

from studio import config
from studio.graphe import Graphe

KIT_CORPUS = config.CORPUS / "kit-graphe-codex" / "tools" / "valider_graphe.py"


def test_graphe_charge(g):
    assert g.meta.get("schema_version") == "1.0"
    assert len(g.par_type["subject"]) == 5
    assert len(g.par_type["concept"]) > 100
    assert all(e["source"] in g.noeuds and e["target"] in g.noeuds for e in g.relations)
    assert g.annee["concept:acp"] == 1


def test_identifiants_du_squelette_presents(g):
    brut = {json.loads(l)["id"] for l in open(config.GRAPHE / "nodes.jsonl", encoding="utf-8")}
    squelette = {json.loads(l)["id"]
                 for l in open(config.DATA / "kit" / "graph" / "nodes.jsonl", encoding="utf-8")}
    assert squelette <= brut


def test_validateur_du_kit():
    r = subprocess.run([sys.executable, "-I", str(KIT_CORPUS), "graph", "--corpus", "."],
                       cwd=config.CORPUS, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "ERREURS (0)" in r.stdout
    # Graphe de la passe v3 (bascule du 2026-12-07) : un seul avertissement toléré, les 3 articles
    # dont Codex a retiré la seule relation covers, fausse ; on n'en recrée pas : ils sortent de
    # l'onglet Article. Tout autre avertissement fait échouer le test.
    avert = re.search(r"AVERTISSEMENTS \((\d+)\)\n(.*?)\n\n", r.stdout + "\n\n", re.S)
    lignes = [l for l in avert.group(2).splitlines() if l.strip().startswith("-")] if avert else []
    assert all(l.strip().startswith("- 3 document(s) sans relation covers") for l in lignes), lignes
    assert len(lignes) <= 1, lignes


def test_aucun_document_exclu(g):
    """Décision du 2026-12-06 (soir) : les livres sont traités comme les autres documents."""
    assert g.exclus == config.DOCUMENTS_EXCLUS == frozenset()
    livres = [d for d in g.documents() if d["doc_kind"] == "book"]
    assert len(livres) == 4


def test_exclusion_par_identifiant_et_par_motif(tmp_path, monkeypatch):
    """Le mécanisme reste disponible : par identifiant, et par motif de nom de fichier."""
    (tmp_path / "graph").mkdir()
    noeuds = [{"id": "document:book.x.a", "type": "document", "label": "A",
               "path": "livres/x/Livre_--_Source’s_Exclue.pdf"},
              {"id": "document:book.x.b", "type": "document", "label": "B", "path": "livres/x/b.pdf"},
              {"id": "document:book.x.c", "type": "document", "label": "C", "path": "livres/x/c.pdf"}]
    (tmp_path / "graph" / "nodes.jsonl").write_text(
        "\n".join(json.dumps(n, ensure_ascii=False) for n in noeuds) + "\n", encoding="utf-8")
    (tmp_path / "graph" / "edges.jsonl").write_text("", encoding="utf-8")
    monkeypatch.setattr(config, "MOTIFS_EXCLUSION", ("source's exclue", "source's_exclue"))
    h = Graphe(tmp_path / "graph", exclus={"document:book.x.c"})
    assert set(h.noeuds) == {"document:book.x.b"}
    monkeypatch.setattr(config, "MOTIFS_EXCLUSION", ())
    assert len(Graphe(tmp_path / "graph", exclus=set()).noeuds) == 3


def test_chemin_document(g):
    doc = next(d for d in g.documents() if d["path"].endswith(".pdf"))
    assert g.chemin_document(doc["id"]).is_file()
    assert g.chemin_document("document:inconnu") is None
    assert g.chemin_document("concept:acp") is None
    livre = next(d["id"] for d in g.documents() if d["doc_kind"] == "book")
    assert g.chemin_document(livre).is_file()


def test_ponts(g):
    ponts = [e for e in g.relations if e["bridge"]]
    assert ponts
    for e in ponts:
        assert not (g.matieres[e["source"]] & g.matieres[e["target"]])


def test_libelles_de_remplacement(g):
    for nid, libelle in config.LIBELLES_REMPLACEMENT.items():
        n = g.noeuds[nid]
        assert n["label"] == libelle and n["label_graphe"] != libelle
        assert n["title"] == libelle
    brut = {json.loads(l)["id"]: json.loads(l)["label"]
            for l in open(config.GRAPHE / "nodes.jsonl", encoding="utf-8")}
    assert brut["document:article.ml-dl.the-acceleration-of-machine-le"] == "00001.tif"  # graphe intact
    assert not any(g.noeuds[a]["label"].endswith((".tif", ".dvi")) for a in g.articles_avec_covers())


def test_aucun_article_affiche_un_nom_de_fichier_tronque(g):
    """Aucun libellé d'article n'est son nom de fichier coupé à 30 caractères (décision du
    2026-12-07). Les libellés égaux à un nom de fichier non tronqué ont été comparés à la page de
    titre : 4 remplacés, 4 gardés car identiques (voir studio/config.py)."""
    import re
    for d in g.documents():
        if d["doc_kind"] != "article":
            continue
        nom = d["path"].rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if len(nom) == 30:
            assert re.sub(r"[_\s]+", " ", nom).strip().lower() != d["label"].strip().lower(), d["id"]
