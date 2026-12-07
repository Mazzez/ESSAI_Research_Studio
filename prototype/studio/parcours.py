"""Parcours de révision et préparation de la lecture d'un article.

Ordre d'apprentissage (contrat § 4) : `A prerequisite_of B` met A avant B ;
`A uses B` et `A extends B` mettent B avant A.
"""
import heapq
from collections import defaultdict
from urllib.parse import quote

from .graphe import Graphe, normalise

PROFONDEUR = 3
RANG_ROLE = {"definition": 0, "example": 1, "deepening": 2, "application": 3, "exercise": 4}
RANG_DOC = {"course": 0, "exercises": 1, "book": 2, "article": 3}
NOM_ANNEE = {1: "1re année", 2: "2e année", 3: "3e année", None: "Hors cours"}


def url_document(doc_id: str, page: int | None = None) -> str:
    return f"/docs/{quote(doc_id, safe=':.-')}" + (f"#page={page}" if page else "")


def aretes_ordre(g: Graphe):
    """(avant, après, relation) pour chaque relation d'ordre du graphe."""
    for e in g.relations:
        if e["type"] == "prerequisite_of":
            yield e["source"], e["target"], e
        elif e["type"] in ("uses", "extends"):
            yield e["target"], e["source"], e


def _avant(g: Graphe) -> dict[str, list[tuple[str, dict]]]:
    cache = getattr(g, "_cache_avant", None)
    if cache is None:
        cache = defaultdict(list)
        for a, b, e in aretes_ordre(g):
            if g.noeuds[a]["type"] == "concept" and g.noeuds[b]["type"] == "concept":
                cache[b].append((a, e))
        g._cache_avant = cache
    return cache


def phrase_relation(g: Graphe, e: dict) -> str:
    if e.get("justification"):
        return e["justification"]
    s, t = g.label(e["source"]), g.label(e["target"])
    return {"prerequisite_of": f"{s} est à comprendre avant {t}.",
            "uses": f"{s} utilise {t}.",
            "extends": f"{s} généralise ou prolonge {t}."}.get(e["type"], f"{s} → {t}")


def ancetres(g: Graphe, cibles: list[str], profondeur: int = PROFONDEUR) -> dict[str, dict]:
    """Notions à voir avant les cibles, sur `profondeur` niveaux au plus (parcours en largeur).
    Pour chacune : niveau, relation qui l'a fait entrer et notion qu'elle prépare."""
    avant = _avant(g)
    trouves: dict[str, dict] = {}
    front = list(dict.fromkeys(cibles))
    vus = set(front)
    for niveau in range(1, profondeur + 1):
        suivant = []
        for x in front:
            for a, e in sorted(avant.get(x, ()), key=lambda p: normalise(g.label(p[0]))):
                if a in vus:
                    if a in trouves and x not in trouves[a]["pour"]:
                        trouves[a]["pour"].append(x)
                    continue
                vus.add(a)
                trouves[a] = {"niveau": niveau, "relation": e, "vers": x, "pour": [x]}
                suivant.append(a)
        front = suivant
    return trouves


def tri_topologique(g: Graphe, ids: list[str], niveaux: dict[str, int] | None = None) -> list[str]:
    """Tri de Kahn restreint à `ids` ; à choix égal : année, puis notions les plus profondes,
    puis libellé. Un cycle (interdit par le contrat) ne bloque pas : le reste est ajouté."""
    ens = set(ids)
    succ, deg = defaultdict(set), {i: 0 for i in ens}
    for a, b, _ in aretes_ordre(g):
        if a in ens and b in ens and b not in succ[a]:
            succ[a].add(b)
            deg[b] += 1

    niveaux = niveaux or {}

    def cle(i):
        return (g.annee.get(i) or 4, -niveaux.get(i, 0), normalise(g.label(i)), i)

    tas = [(cle(i), i) for i in ens if deg[i] == 0]
    heapq.heapify(tas)
    ordre = []
    while tas:
        _, i = heapq.heappop(tas)
        ordre.append(i)
        for j in succ[i]:
            deg[j] -= 1
            if deg[j] == 0:
                heapq.heappush(tas, (cle(j), j))
    reste = sorted(ens - set(ordre), key=cle)
    return ordre + reste


def _premiere_page(preuves: list[dict], doc: str | None = None) -> tuple[str, int | None, str] | None:
    for p in preuves or []:
        if doc and p.get("document") != doc:
            continue
        pages = p.get("pages") or []
        return p["document"], (pages[0] if pages else None), p.get("locator", "")
    return None


def meilleure_page(g: Graphe, concept_id: str) -> dict | None:
    """Où revoir une notion : un cours avec role « definition » d'abord, puis la preuve du
    taught_in, puis toute autre page de cours ou de TD qui la traite."""
    candidats = []
    for e in g.entr(concept_id, "covers"):
        doc = g.noeuds[e["source"]]
        trouve = _premiere_page(e.get("evidence"), e["source"])
        if not trouve:
            continue
        rang_doc = RANG_DOC.get(doc.get("doc_kind"), 9)
        rang_role = RANG_ROLE.get(e.get("role"), 9)
        if rang_doc == 0 and rang_role == 0:
            priorite = 0
        elif rang_doc <= 1:
            priorite = 2
        else:
            priorite = 3
        candidats.append(((priorite, rang_role, rang_doc, -e.get("confidence", 0),
                           normalise(doc["label"])), trouve, e.get("role")))
    for e in g.sort(concept_id, "taught_in"):
        trouve = _premiere_page(e.get("evidence"))
        if trouve:
            candidats.append(((1, 0, 0, -e.get("confidence", 0), ""), trouve, "taught_in"))
    if not candidats:
        return None
    _, (doc, page, locator), role = min(candidats, key=lambda c: c[0])
    return {"document": doc, "libelle": g.label(doc), "page": page, "locator": locator,
            "role": role, "url": url_document(doc, page)}


def _etape(g: Graphe, cid: str, info: dict | None) -> dict:
    n = g.noeuds[cid]
    d = {"id": cid, "libelle": n["label"], "annee": g.annee.get(cid),
         "matieres": [g.label(s) for s in g.matieres_triees(cid)],
         "description": n.get("description", ""), "page": meilleure_page(g, cid)}
    if info:
        e = info["relation"]
        d.update({"niveau": info["niveau"], "relation": e["type"],
                  "justification": phrase_relation(g, e),
                  "vers": info["vers"], "vers_libelle": g.label(info["vers"]),
                  "pour": info["pour"]})
    return d


def _groupes(etapes: list[dict]) -> list[dict]:
    """Suites consécutives d'une même année : l'ordre du tri n'est jamais cassé."""
    groupes = []
    for et in etapes:
        a = et["annee"]
        if not groupes or groupes[-1]["annee"] != a:
            groupes.append({"annee": a, "titre": NOM_ANNEE.get(a, f"{a}e année"), "etapes": []})
        groupes[-1]["etapes"].append(et)
    return groupes


def parcours(g: Graphe, concept_id: str, profondeur: int = PROFONDEUR) -> dict:
    if concept_id not in g.noeuds or g.noeuds[concept_id]["type"] != "concept":
        raise KeyError(concept_id)
    anc = ancetres(g, [concept_id], profondeur)
    ordre = tri_topologique(g, list(anc), {c: i["niveau"] for c, i in anc.items()})
    etapes = [_etape(g, c, anc[c]) for c in ordre]
    return {"cible": _etape(g, concept_id, None), "etapes": etapes, "groupes": _groupes(etapes),
            "profondeur": profondeur}


def preparer_article(g: Graphe, doc_id: str, profondeur: int = PROFONDEUR) -> dict:
    n = g.noeuds.get(doc_id)
    if not n or n["type"] != "document" or n.get("doc_kind") != "article":
        raise KeyError(doc_id)
    covers = sorted(g.sort(doc_id, "covers"), key=lambda e: normalise(g.label(e["target"])))
    traites, nouvelles = [], []
    for e in covers:
        c = e["target"]
        if g.noeuds[c]["type"] != "concept":
            continue
        page = _premiere_page(e.get("evidence"), doc_id)
        item = {"id": c, "libelle": g.label(c), "annee": g.annee.get(c),
                "matieres": [g.label(s) for s in g.matieres_triees(c)],
                "description": g.noeuds[c].get("description", ""), "role": e.get("role"),
                "page_article": page[1] if page else None,
                "url_article": url_document(doc_id, page[1] if page else None)}
        (traites if g.enseigne(c) else nouvelles).append(item)
    cibles = [t["id"] for t in traites] + [t["id"] for t in nouvelles]
    anc = ancetres(g, cibles, profondeur)
    # Le parcours contient les notions du cours traitées par l'article et ce qu'il faut voir
    # avant ; les notions hors cours sont listées à part.
    ids_cours = [t["id"] for t in traites] + [a for a in anc if a not in cibles]
    ordre = tri_topologique(g, ids_cours, {c: i["niveau"] for c, i in anc.items()})
    etapes = []
    for c in ordre:
        et = _etape(g, c, anc.get(c))
        et["traite_par_article"] = c in {t["id"] for t in traites}
        etapes.append(et)
    return {"id": doc_id, "libelle": n["label"], "titre": n.get("title") or n["label"],
            "auteurs": n.get("authors") or [], "annee_publication": n.get("pub_year"),
            "langue": n.get("language"), "pages": n.get("pages"),
            "matieres": [g.label(s) for s in g.matieres_triees(doc_id)],
            "url": url_document(doc_id), "concepts_cours": traites,
            "notions_nouvelles": nouvelles, "etapes": etapes, "groupes": _groupes(etapes)}
