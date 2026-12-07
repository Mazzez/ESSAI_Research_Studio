#!/usr/bin/env python3
"""Contrôle des pages citées en preuve dans le graphe.

Pour chaque page citée dans `evidence`, vérifie que le libellé ou un alias du concept
(ou de l'outil, ou du chapitre pour part_of) apparaît sur la page citée ou sur une page
voisine (±1), sans tenir compte des accents ni des majuscules. Deux taux :
- strict : libellé ou alias tel quel (mots entiers ; tirets et apostrophes = espaces) ;
- souple : même chose, en acceptant singulier et pluriel (s ou x final de chaque mot).

Sorties : data/controle-pages.json et data/controle-pages.md (liste complète des échecs).
Usage : .venv/bin/python scripts/controle_pages.py
"""
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from studio import config  # noqa: E402
from studio.graphe import Graphe  # noqa: E402
from studio.index import textes_document  # noqa: E402

CONCEPT_CONCEPT = {"uses", "is_a", "extends", "prerequisite_of", "evaluated_by", "related_to"}


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t or "")
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", t)            # césure en fin de ligne
    t = re.sub(r"[\-‐‑–—'’`´_/]", " ", t)
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def motif(terme: str, souple: bool) -> re.Pattern | None:
    mots = norm(terme).split()
    if not mots or (len(mots) == 1 and len(mots[0]) < 2):
        return None
    if souple:
        parts = [re.escape(re.sub(r"(?<=\w\w)[sx]$", "", m)) + "[sx]?" if len(m) > 3
                 else re.escape(m) for m in mots]
    else:
        parts = [re.escape(m) for m in mots]
    return re.compile(r"(?<![a-z0-9])" + r"\s".join(parts) + r"(?![a-z0-9])")


def termes(g: Graphe, nid: str) -> list[str]:
    n = g.noeuds[nid]
    if n["type"] == "concept":
        return g.termes(nid)
    t = [n["label"], *n.get("aliases", [])]
    if n["type"] == "chapter":  # « 1.a Tâches spécialisées du NLP » -> « Tâches spécialisées du NLP »
        t.append(re.sub(r"^[0-9]+(\.[0-9a-z]+)*\.?\s*", "", n["label"]))
    return t


def sujets(g: Graphe, e: dict) -> list[str]:
    t = e["type"]
    if t == "covers":
        return [e["target"]]
    if t == "taught_in":
        return [e["source"]]
    if t in CONCEPT_CONCEPT or t == "implemented_by":
        return [e["source"], e["target"]]
    if t == "part_of":
        return [e["source"]]
    return []


def main():
    g = Graphe()
    textes = {}
    hors = Counter()
    controles, echecs = [], []
    par_type = defaultdict(lambda: [0, 0, 0])  # total, strict, souple
    for e in g.relations:
        objets = sujets(g, e)
        if not objets or not e.get("evidence"):
            continue
        strict = [m for x in objets for t in termes(g, x) for m in [motif(t, False)] if m]
        souple = [m for x in objets for t in termes(g, x) for m in [motif(t, True)] if m]
        for p in e["evidence"]:
            doc = p["document"]
            if doc not in textes:
                d = g.noeuds[doc]
                if d.get("text_layer") is False:
                    textes[doc] = None
                else:
                    t = textes_document(g, doc)
                    textes[doc] = [norm(x) for x in t["pages"]] if t else None
            pages = textes[doc]
            for page in p.get("pages") or []:
                if pages is None:
                    hors["scanné" if g.noeuds[doc].get("text_layer") is False else "sans texte"] += 1
                    continue
                if not 1 <= page <= len(pages):
                    ok_s = ok_l = False
                else:
                    zone = " \n ".join(pages[max(0, page - 2):page + 1])
                    ok_s = any(m.search(zone) for m in strict)
                    ok_l = ok_s or any(m.search(zone) for m in souple)
                controles.append((ok_s, ok_l))
                pt = par_type[e["type"]]
                pt[0] += 1
                pt[1] += ok_s
                pt[2] += ok_l
                if not ok_l:
                    echecs.append({"relation": e["type"], "source": e["source"], "cible": e["target"],
                                   "termes": [t for x in objets for t in termes(g, x)],
                                   "document": doc, "libelle_document": g.label(doc), "page": page,
                                   "pages_document": len(pages), "locator": p.get("locator", "")})
    # Les preuves vers des documents exclus ont été retirées au chargement : on les compte à part.
    brut = [json.loads(l) for l in open(config.GRAPHE / "edges.jsonl", encoding="utf-8")]
    hors["document exclu"] = sum(len(p.get("pages") or []) for e in brut for p in e.get("evidence") or []
                                 if p.get("document") in g.exclus)
    # Taux principal : preuves des concepts (et outils). part_of (titres de chapitres) à part.
    n = sum(v[0] for t, v in par_type.items() if t != "part_of")
    strict_ok = sum(v[1] for t, v in par_type.items() if t != "part_of")
    souple_ok = sum(v[2] for t, v in par_type.items() if t != "part_of")
    po = par_type.get("part_of", [0, 0, 0])
    bilan = {"pages_controlees": n, "strict": strict_ok, "souple": souple_ok,
             "taux_strict": round(100 * strict_ok / n, 1) if n else None,
             "taux_souple": round(100 * souple_ok / n, 1) if n else None,
             "non_controlees": dict(hors),
             "par_relation": {t: {"pages": v[0], "strict": v[1], "souple": v[2]}
                              for t, v in sorted(par_type.items())},
             "echecs": echecs}
    (config.DATA / "controle-pages.json").write_text(json.dumps(bilan, ensure_ascii=False, indent=1),
                                                    encoding="utf-8")
    lignes = ["# Contrôle des pages citées en preuve", "",
              f"Graphe : {config.GRAPHE.resolve()} (étape « {g.meta.get('stage')} »).", "",
              f"- Pages contrôlées (preuves des concepts et des outils) : {n}",
              f"- Réussite stricte (libellé ou alias tel quel, page ±1) : {strict_ok} ({bilan['taux_strict']} %)",
              f"- Réussite en acceptant singulier/pluriel : {souple_ok} ({bilan['taux_souple']} %)",
              f"- À part, `part_of` (titre du chapitre sur la page) : {po[1]} sur {po[0]}",
              f"- Non contrôlées : {dict(hors)}", "",
              "| Relation | Pages | Strict | Souple |", "|---|---|---|---|"]
    for t, v in bilan["par_relation"].items():
        lignes.append(f"| {t} | {v['pages']} | {v['strict']} | {v['souple']} |")
    echecs.sort(key=lambda x: (x["relation"] == "part_of", x["libelle_document"], x["page"]))
    lignes += ["", f"## Échecs ({len(echecs)}, dont {po[0] - po[2]} part_of en fin de liste)", "",
               "| Relation | Source → cible | Document | Page | Repère |", "|---|---|---|---|---|"]
    for x in echecs:
        lignes.append(f"| {x['relation']} | `{x['source']}` → `{x['cible']}` | {x['libelle_document']} | "
                      f"{x['page']} / {x['pages_document']} | {x['locator'][:80].replace('|', '/')} |")
    (config.DATA / "controle-pages.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print("\n".join(lignes[:13 + len(bilan["par_relation"])]))
    print(f"\nListe complète : {config.DATA / 'controle-pages.md'}")


if __name__ == "__main__":
    main()
