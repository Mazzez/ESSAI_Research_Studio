"""Chargement du graphe (contrat v1.0) et index en mémoire.

Le graphe n'est jamais modifié : les documents exclus (config.DOCUMENTS_EXCLUS et
config.MOTIFS_EXCLUSION) sont seulement filtrés à la lecture, avec leurs relations.
"""
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

from . import config

# Relations entre concepts qui portent du sens (celles de l'aperçu du kit).
SEMANTIQUES = {"prerequisite_of", "uses", "extends", "is_a", "evaluated_by", "related_to"}
ORDRE_MATIERES = ["subject:analyse-donnees", "subject:data-mining", "subject:ml-dl",
                  "subject:ai-nlp", "subject:llm"]


def normalise(texte: str) -> str:
    """Minuscules sans accents, espaces réduits (comparaisons de libellés)."""
    t = unicodedata.normalize("NFKD", texte or "").replace("’", "'")
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r"\s+", " ", t).strip()


def _lire_jsonl(chemin: Path) -> list[dict]:
    objets = []
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            if ligne.strip():
                objets.append(json.loads(ligne))
    return objets


def _exclu_par_nom(chemin: str) -> bool:
    nom = normalise(chemin.rsplit("/", 1)[-1])
    return any(m in nom for m in config.MOTIFS_EXCLUSION)


class Graphe:
    def __init__(self, dossier: Path | str | None = None,
                 exclus: frozenset[str] | set[str] | None = None):
        self.dossier = Path(dossier or config.GRAPHE)
        self.racine_corpus = self.dossier.resolve().parent
        brut = _lire_jsonl(self.dossier / "nodes.jsonl")
        meta = self.dossier / "meta.json"
        self.meta = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}

        exclus = set(config.DOCUMENTS_EXCLUS if exclus is None else exclus)
        exclus |= {n["id"] for n in brut
                   if n.get("type") == "document" and _exclu_par_nom(n.get("path", ""))}
        self.exclus = frozenset(e for e in exclus if any(n["id"] == e for n in brut))

        self.noeuds: dict[str, dict] = {n["id"]: n for n in brut if n["id"] not in self.exclus}
        # Libellés de remplacement (affichage et tri) ; le libellé du graphe reste dans label_graphe.
        for nid, libelle in config.LIBELLES_REMPLACEMENT.items():
            n = self.noeuds.get(nid)
            if n and libelle:
                n["label_graphe"] = n["label"]
                if n.get("title") in (None, "", n["label"]):
                    n["title"] = libelle
                n["label"] = libelle
        self.relations: list[dict] = [
            e for e in _lire_jsonl(self.dossier / "edges.jsonl")
            if e["source"] in self.noeuds and e["target"] in self.noeuds]
        # Les preuves qui citent un document exclu disparaissent aussi.
        for e in self.relations:
            if e.get("evidence"):
                e["evidence"] = [p for p in e["evidence"] if p.get("document") in self.noeuds]

        self.par_type: dict[str, list[str]] = defaultdict(list)
        for nid, n in self.noeuds.items():
            self.par_type[n["type"]].append(nid)
        self.sortants: dict[str, list[dict]] = defaultdict(list)
        self.entrants: dict[str, list[dict]] = defaultdict(list)
        for e in self.relations:
            self.sortants[e["source"]].append(e)
            self.entrants[e["target"]].append(e)

        self._matieres_et_annees()
        for e in self.relations:
            ms, mt = self.matieres[e["source"]], self.matieres[e["target"]]
            e["bridge"] = (e["type"] in SEMANTIQUES
                           and self.noeuds[e["source"]]["type"] == "concept"
                           and bool(ms) and bool(mt) and not (ms & mt))

    # ------------------------------------------------------------------ matières et années
    def _matieres_et_annees(self):
        """Matières d'un concept : celles de ses chapitres (taught_in). Outils : par les
        concepts qu'ils mettent en œuvre. Année : la plus petite des matières."""
        self.matieres: dict[str, set[str]] = defaultdict(set)
        for nid, n in self.noeuds.items():
            if n["type"] == "subject":
                self.matieres[nid].add(nid)
            elif n["type"] in ("chapter", "document") and n.get("subject") in self.noeuds:
                self.matieres[nid].add(n["subject"])
        for e in self.relations:
            if e["type"] == "taught_in":
                self.matieres[e["source"]] |= self.matieres[e["target"]]
        for e in self.relations:
            if e["type"] == "implemented_by":
                self.matieres[e["target"]] |= self.matieres[e["source"]]
        self.annee: dict[str, int | None] = {}
        for nid, n in self.noeuds.items():
            annees = [self.noeuds[s].get("study_year") for s in self.matieres[nid]]
            annees = [a for a in annees if a]
            self.annee[nid] = None if n["type"] == "tool" or not annees else min(annees)

    def matieres_triees(self, nid: str) -> list[str]:
        def rang(s):
            return (self.noeuds[s].get("study_year") or 9,
                    ORDRE_MATIERES.index(s) if s in ORDRE_MATIERES else 99)
        return sorted(self.matieres[nid], key=rang)

    # ------------------------------------------------------------------ accès
    def label(self, nid: str) -> str:
        n = self.noeuds.get(nid)
        return n["label"] if n else nid

    def sort(self, nid: str, type_: str) -> list[dict]:
        return [e for e in self.sortants.get(nid, ()) if e["type"] == type_]

    def entr(self, nid: str, type_: str) -> list[dict]:
        return [e for e in self.entrants.get(nid, ()) if e["type"] == type_]

    def relations_entre(self, a: str, autres: list[str] | set[str]) -> list[dict]:
        """Relations entre `a` et l'un des `autres`, dans un sens ou dans l'autre."""
        autres = set(autres)
        return [e for e in self.sortants.get(a, ()) if e["target"] in autres] + \
               [e for e in self.entrants.get(a, ()) if e["source"] in autres]

    def enseigne(self, concept_id: str) -> bool:
        return bool(self.sort(concept_id, "taught_in"))

    def chemin_document(self, doc_id: str) -> Path | None:
        """Chemin du fichier d'un document connu du graphe (jamais un chemin libre)."""
        n = self.noeuds.get(doc_id)
        if not n or n["type"] != "document" or not n.get("path"):
            return None
        p = (self.racine_corpus / n["path"]).resolve()
        if not p.is_relative_to(self.racine_corpus) or not p.is_file():
            return None
        return p

    def documents(self) -> list[dict]:
        return [self.noeuds[d] for d in self.par_type["document"]]

    def articles_avec_covers(self) -> list[str]:
        ids = [d for d in self.par_type["document"]
               if self.noeuds[d].get("doc_kind") == "article" and self.sort(d, "covers")]
        return sorted(ids, key=lambda d: normalise(self.label(d)))

    def degre(self, nid: str) -> int:
        return sum(1 for e in self.sortants.get(nid, ()) if e["type"] in SEMANTIQUES) + \
               sum(1 for e in self.entrants.get(nid, ()) if e["type"] in SEMANTIQUES)

    def termes(self, concept_id: str) -> list[str]:
        """Libellé et alias, plus le libellé sans sa parenthèse finale (« … (ACP) »)."""
        n = self.noeuds[concept_id]
        t = [n["label"], *n.get("aliases", [])]
        sans = re.sub(r"\s*\([^)]*\)\s*$", "", n["label"]).strip()
        if sans and sans != n["label"]:
            t.append(sans)
        m = re.search(r"\(([^)]+)\)\s*$", n["label"])
        if m:
            t.append(m.group(1))
        vus, res = set(), []
        for x in t:
            k = normalise(x)
            if k and k not in vus:
                vus.add(k)
                res.append(x)
        return res


_GRAPHE: Graphe | None = None


def charger(recharger: bool = False) -> Graphe:
    global _GRAPHE
    if _GRAPHE is None or recharger:
        _GRAPHE = Graphe()
    return _GRAPHE
