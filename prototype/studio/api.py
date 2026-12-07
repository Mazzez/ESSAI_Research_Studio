"""API d'ESSAI Research Studio (FastAPI), servie par uvicorn sur 127.0.0.1:8100.

Aucun chemin de fichier n'est envoyé à la page : les documents sont désignés par leur
identifiant et leur libellé, et /docs/{id} ne sert que des fichiers connus du graphe.
"""
import asyncio
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from . import config, graphe, index, ollama, rag
from .graphe import normalise
from .parcours import parcours as calcul_parcours
from .parcours import preparer_article, url_document

DEMARRAGE = time.time()


@asynccontextmanager
async def cycle(_app):
    graphe.charger()
    try:
        index.charger()
    except Exception:  # l'appli démarre quand même ; /api/sante le signale
        pass
    yield


app = FastAPI(title="ESSAI Research Studio", docs_url=None, redoc_url=None, openapi_url=None,
              lifespan=cycle)

CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data:; font-src 'self' data:; connect-src 'self'; object-src 'none'; "
       "base-uri 'none'; frame-ancestors 'none'; form-action 'self'")


@app.middleware("http")
async def entetes(request: Request, appel):
    r = await appel(request)
    r.headers["X-Content-Type-Options"] = "nosniff"
    r.headers["Referrer-Policy"] = "no-referrer"
    if r.headers.get("content-type", "").startswith("text/html"):
        r.headers["Content-Security-Policy"] = CSP
    return r


def G() -> graphe.Graphe:
    return graphe.charger()


def IDX() -> index.Index | None:
    try:
        return index.charger()
    except Exception:  # index absent ou en cours de construction
        return None


# ---------------------------------------------------------------------- graphe
CHAMPS_PRIVES = {"path", "sha256"}


def _noeud_public(g, n: dict) -> dict:
    d = {k: v for k, v in n.items() if k not in CHAMPS_PRIVES}
    d["subjects"] = g.matieres_triees(n["id"])
    d["year"] = g.annee.get(n["id"])
    d["degree"] = g.degre(n["id"])
    return d


def _relation_publique(e: dict, i: int) -> dict:
    d = {k: e[k] for k in ("source", "target", "type", "origin", "confidence", "bridge") if k in e}
    for k in ("justification", "role"):
        if e.get(k):
            d[k] = e[k]
    d["id"] = f"e{i}"
    return d


@app.get("/api/graph")
def api_graph():
    g = G()
    return {"meta": g.meta,
            "nodes": [_noeud_public(g, n) for n in g.noeuds.values()],
            "edges": [_relation_publique(e, i) for i, e in enumerate(g.relations)],
            "articles_avec_covers": g.articles_avec_covers()}


def _preuves(g, preuves: list[dict]) -> list[dict]:
    res = []
    for p in preuves or []:
        doc = p.get("document")
        if doc not in g.noeuds:
            continue
        res.append({"document": doc, "libelle": g.label(doc), "locator": p.get("locator", ""),
                    "pages": [{"n": n, "url": url_document(doc, n)} for n in p.get("pages") or []]})
    return res


def _item(g, e: dict, autre: str) -> dict:
    n = g.noeuds[autre]
    return {"id": autre, "libelle": n["label"], "type": n["type"], "relation": e["type"],
            "role": e.get("role"), "justification": e.get("justification"),
            "origine": e.get("origin"), "confiance": e.get("confidence"),
            "pont": e.get("bridge", False), "annee": g.annee.get(autre),
            "doc_kind": n.get("doc_kind"), "preuves": _preuves(g, e.get("evidence"))}


@app.get("/api/concept/{nid:path}")
def api_concept(nid: str):
    g = G()
    n = g.noeuds.get(nid)
    if not n:
        raise HTTPException(404, "nœud inconnu")
    autre = lambda e: e["target"] if e["source"] == nid else e["source"]  # noqa: E731
    sort, entr = g.sort, g.entr
    sections = [
        ("À revoir avant", entr(nid, "prerequisite_of") + sort(nid, "uses") + sort(nid, "extends")),
        ("Ce qui l'utilise ou le prolonge", sort(nid, "prerequisite_of") + entr(nid, "uses") + entr(nid, "extends")),
        ("Est une sorte de", sort(nid, "is_a")),
        ("Cas particuliers", entr(nid, "is_a")),
        ("Évalué par", sort(nid, "evaluated_by")),
        ("Sert à évaluer", entr(nid, "evaluated_by")),
        ("Lié à", sort(nid, "related_to") + entr(nid, "related_to")),
        ("Outils", sort(nid, "implemented_by")),
        ("Met en œuvre", entr(nid, "implemented_by")),
        ("Enseigné dans", sort(nid, "taught_in")),
        ("Documents qui le traitent", entr(nid, "covers")),
        ("Concepts traités", sort(nid, "covers")),
        ("Fait partie de", sort(nid, "part_of")),
        ("Contient", entr(nid, "part_of")),
        ("Concepts enseignés ici", entr(nid, "taught_in")),
        ("Documents recommandés", sort(nid, "recommends")),
        ("Recommandé par", entr(nid, "recommends")),
    ]
    rang_doc = {"course": 0, "exercises": 1, "book": 2, "article": 3}
    out = []
    for titre, aretes in sections:
        items = [_item(g, e, autre(e)) for e in aretes]
        if titre == "Documents qui le traitent":
            items.sort(key=lambda x: (rang_doc.get(x["doc_kind"], 9), x["role"] != "definition",
                                      normalise(x["libelle"])))
        if items:
            out.append({"titre": titre, "items": items})
    d = _noeud_public(g, n)
    d["matieres"] = [g.label(s) for s in d["subjects"]]
    d["sections"] = out
    if n["type"] == "document":
        d["url"] = url_document(nid)
        d["scanne"] = n.get("text_layer") is False
        d["article_preparable"] = nid in set(g.articles_avec_covers())
    return d


@app.get("/api/recherche")
def api_recherche(q: str = "", limite: int = 20):
    g = G()
    qn = normalise(q)
    if len(qn) < 2:
        return {"resultats": []}
    res = []
    for nid, n in g.noeuds.items():
        if n["type"] not in ("concept", "tool", "document"):
            continue
        termes = [n["label"], *n.get("aliases", [])]
        cles = [normalise(t) for t in termes]
        if any(c == qn for c in cles):
            score = 0
        elif any(c.startswith(qn) for c in cles):
            score = 1
        elif any(qn in c for c in cles):
            score = 2
        else:
            continue
        res.append((score, {"concept": 0, "tool": 1, "document": 2}[n["type"]], normalise(n["label"]),
                    {"id": nid, "libelle": n["label"], "type": n["type"], "annee": g.annee.get(nid)}))
    res.sort(key=lambda r: r[:3])
    return {"resultats": [r[3] for r in res[:max(1, min(limite, 50))]]}


# ---------------------------------------------------------------------- parcours et articles
@app.get("/api/parcours")
def api_parcours(concept: str):
    try:
        return calcul_parcours(G(), concept)
    except KeyError:
        raise HTTPException(404, "concept inconnu")


@app.get("/api/articles")
def api_articles():
    g = G()
    res = []
    for a in g.articles_avec_covers():
        n = g.noeuds[a]
        res.append({"id": a, "libelle": n["label"], "annee_publication": n.get("pub_year"),
                    "matieres": [g.label(s) for s in g.matieres_triees(a)],
                    "concepts": len(g.sort(a, "covers"))})
    return {"articles": res}


@app.get("/api/article/{doc_id:path}")
def api_article(doc_id: str):
    g = G()
    if doc_id not in set(g.articles_avec_covers()):
        raise HTTPException(404, "article inconnu ou sans concept relié")
    return preparer_article(g, doc_id)


# ---------------------------------------------------------------------- questions
class Question(BaseModel):
    question: str = Field(min_length=2, max_length=2000)
    document: str | None = None
    modele: str | None = None       # une clé de config.MODELES_CHAT ; défaut : config.MODELE_CHAT


def _modele(modele: str | None) -> str:
    if modele is None:
        return config.MODELE_CHAT
    if modele not in config.MODELES_CHAT:
        raise HTTPException(422, "modèle inconnu")
    return modele


@app.post("/api/question")
async def api_question(q: Question):
    g = G()
    idx = IDX()
    if q.document and q.document not in g.noeuds:
        raise HTTPException(404, "document inconnu")
    modele = _modele(q.modele)
    if idx is None or not len(idx):
        raise HTTPException(503, "index absent : lancer scripts/indexer.py")
    return StreamingResponse(rag.repondre(g, idx, q.question, q.document, modele=modele),
                             media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


# ---------------------------------------------------------------------- documents
@app.get("/docs/{doc_id:path}")
def docs(doc_id: str):
    g = G()
    fichier = index.fichier_a_servir(g, doc_id)
    if fichier is None:
        raise HTTPException(404, "document inconnu")
    # Pas de nom de fichier dans les en-têtes : le navigateur affiche le PDF en ligne.
    return FileResponse(fichier, media_type="application/pdf",
                        headers={"Content-Disposition": "inline", "Cache-Control": "private, max-age=3600"})


# ---------------------------------------------------------------------- santé
@app.api_route("/api/sante", methods=["GET", "HEAD"])
async def api_sante():
    g = G()
    idx = IDX()
    try:
        charges = await asyncio.to_thread(ollama.modeles_charges)
        joignable = True
    except Exception:
        charges, joignable = [], False
    return {"graphe": {"charge": True, "etape": g.meta.get("stage"), "genere": g.meta.get("generated_at"),
                       "noeuds": len(g.noeuds), "relations": len(g.relations),
                       "documents_exclus": len(g.exclus)},
            "index": {"passages": len(idx) if idx else 0, "documents": len(idx.documents()) if idx else 0,
                      "concepts": len(idx.concepts_ids) if idx else 0},
            "ollama": {"joignable": joignable, "modeles_charges": charges,
                       "modele_defaut": config.MODELE_CHAT, "chat": config.MODELE_CHAT,
                       "modeles": [{"id": m, "libelle": r["libelle"]} for m, r in config.MODELES_CHAT.items()],
                       "vecteurs": config.MODELE_EMBED, "vecteurs_questions": config.MODELE_EMBED_QUESTIONS,
                       "pret": any((m["nom"] or "").split(":")[0] == config.MODELE_CHAT for m in charges)},
            "cache": {"reponses": len(rag.lire_cache())},
            "demarre_depuis_s": round(time.time() - DEMARRAGE)}


@app.post("/api/prechauffer")
async def api_prechauffer(modele: str | None = None):
    """Charge le modèle par défaut (ou celui demandé) pour 60 min, et bge-m3-cpu."""
    modele = _modele(modele)
    t0 = time.time()
    try:
        await asyncio.to_thread(ollama.prechauffer, "60m", modele=modele)
    except Exception as ex:
        return JSONResponse({"ok": False, "modele": modele, "erreur": type(ex).__name__}, status_code=503)
    return {"ok": True, "modele": modele, "duree_s": round(time.time() - t0, 2)}


# ---------------------------------------------------------------------- page
@app.api_route("/", methods=["GET", "HEAD"], include_in_schema=False)
def page():
    return FileResponse(config.STATIC / "index.html", media_type="text/html")


app.mount("/static", StaticFiles(directory=config.STATIC), name="static")

