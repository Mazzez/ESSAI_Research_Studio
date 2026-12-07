"""Phase 3 : API et page. Les documents ne sont désignés que par identifiant et libellé."""
import json

import pytest
from fastapi.testclient import TestClient

from studio import config, ollama
from studio.api import app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_page_et_entetes(client):
    r = client.get("/")
    assert r.status_code == 200 and "ESSAI Research Studio" in r.text
    assert "script-src 'self'" in r.headers["content-security-policy"]
    assert "cdn" not in r.text.lower() and "http://" not in r.text and "https://" not in r.text
    for f in ["/static/app.js", "/static/style.css", "/static/vendor/vis-network.min.js",
              "/static/vendor/marked.umd.js", "/static/vendor/purify.min.js",
              "/static/vendor/katex/katex.min.js", "/static/vendor/katex/katex.min.css"]:
        assert client.get(f).status_code == 200, f


def test_graphe_sans_chemins_ni_exclus(client, g):
    r = client.get("/api/graph")
    d = r.json()
    assert len(d["nodes"]) == len(g.noeuds)
    texte = r.text
    for n in d["nodes"]:
        assert "path" not in n and "sha256" not in n
    assert ".pdf" not in texte and ".pptx" not in texte  # aucun nom de fichier
    for doc in g.documents():  # aucun nom de fichier dans la réponse
        assert doc["path"].rsplit("/", 1)[-1] not in texte


def test_fiche_concept(client):
    d = client.get("/api/concept/concept:acp").json()
    titres = [s["titre"] for s in d["sections"]]
    assert "À revoir avant" in titres and "Documents qui le traitent" in titres
    assert d["year"] == 1 and d["matieres"]
    for s in d["sections"]:
        for it in s["items"]:
            for p in it["preuves"]:
                assert all(pg["url"].startswith("/docs/document:") for pg in p["pages"])
    assert client.get("/api/concept/concept:inconnu").status_code == 404


def test_recherche(client):
    r = client.get("/api/recherche", params={"q": "ACP"}).json()["resultats"]
    assert r[0]["id"] == "concept:acp"


def test_parcours(client):
    p = client.get("/api/parcours", params={"concept": "concept:afc"}).json()
    assert "concept:acp" in [e["id"] for e in p["etapes"]]
    assert client.get("/api/parcours", params={"concept": "concept:x"}).status_code == 404


def test_articles(client, g):
    arts = client.get("/api/articles").json()["articles"]
    assert len(arts) == len(g.articles_avec_covers()) > 0
    assert all(a["concepts"] >= 1 for a in arts)
    a = client.get("/api/article/" + arts[0]["id"]).json()
    assert a["concepts_cours"] or a["notions_nouvelles"]
    livre = next(d["id"] for d in g.documents() if d["doc_kind"] != "article")
    assert client.get("/api/article/" + livre).status_code == 404


def test_docs(client, g):
    pdf = next(d["id"] for d in g.documents() if d["path"].endswith(".pdf") and d.get("text_layer"))
    r = client.get("/docs/" + pdf)
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf"
    assert r.content[:5] == b"%PDF-"
    assert r.headers["content-disposition"] == "inline"
    pptx = next(d["id"] for d in g.documents() if d["path"].endswith(".pptx"))
    r = client.get("/docs/" + pptx)
    assert r.status_code == 200 and r.content[:5] == b"%PDF-"
    livre = next(d["id"] for d in g.documents() if d["doc_kind"] == "book")
    r = client.get("/docs/" + livre)
    assert r.status_code == 200 and r.content[:5] == b"%PDF-"
    assert r.headers["content-disposition"] == "inline"  # pas de nom de fichier
    for mauvais in ["/docs/../../etc/passwd", "/docs/document:inconnu", "/docs/concept:acp",
                    "/docs/%2e%2e/%2e%2e/etc/passwd"]:
        assert client.get(mauvais).status_code == 404, mauvais


def test_head(client):
    # Les sondes (curl -I, verif-studio.sh) utilisent HEAD.
    assert client.head("/").status_code == 200
    assert client.head("/api/sante").status_code == 200


def test_sante(client):
    s = client.get("/api/sante").json()
    assert s["graphe"]["charge"] and s["graphe"]["etape"] == "7-final"
    assert s["graphe"]["documents_exclus"] == len(config.DOCUMENTS_EXCLUS)
    assert s["index"]["passages"] > 1000
    assert s["ollama"]["modele_defaut"] == config.MODELE_CHAT
    assert {m["id"] for m in s["ollama"]["modeles"]} == set(config.MODELES_CHAT)
    assert isinstance(s["ollama"]["modeles_charges"], list)


def test_modele_inconnu_refuse(client):
    assert client.post("/api/question", json={"question": "Qu'est-ce que l'ACP ?", "modele": "llama"}).status_code == 422
    assert client.post("/api/prechauffer", params={"modele": "llama"}).status_code == 422


def test_question_en_flux(client):
    if ollama.version() is None:
        pytest.skip("Ollama absent")
    evenements = []
    with client.stream("POST", "/api/question",
                       json={"question": "Qu'est-ce qu'un tableau de contingence ?"}) as r:
        assert r.headers["content-type"].startswith("text/event-stream")
        for ligne in r.iter_lines():
            if ligne.startswith("event: "):
                evenements.append(ligne[7:])
            elif ligne.startswith("data: ") and evenements[-1] == "contexte":
                ctx = json.loads(ligne[6:])
                assert ctx["concepts"] and ctx["citations"]
    assert evenements[0] == "etape" and "contexte" in evenements and "texte" in evenements
    assert evenements[-1] == "fin"
    assert client.post("/api/question", json={"question": "x"}).status_code == 422
