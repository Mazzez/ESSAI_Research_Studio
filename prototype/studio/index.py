"""Index des passages : découpage, vecteurs bge-m3, stockage numpy + SQLite.

Organisation de data/index/ :
- textes/<document>.json : texte page par page (après réparation), avec le sha256 du fichier ;
- index.sqlite : tables `documents` (sha256, statut) et `passages` (document, page, texte), et
  `passages_fts`, index plein texte FTS5 des mêmes passages (recherche par mots-clés, BM25),
  tenu à jour par des déclencheurs ; rempli depuis `passages` s'il manque (sans réextraire) ;
- vecteurs/<document>.npy : vecteurs float32 normalisés des passages du document, dans
  l'ordre de leur rang ;
- concepts.npy et concepts.json : vecteurs de « libellé. alias. description » des concepts ;
- pdf/<document>.pdf : diaporamas .pptx convertis en PDF (une page par diapositive).

Réindexation incrémentale : un document n'est retraité que si son sha256 a changé.
"""
import hashlib
import json
import re
import shutil
import sqlite3
import subprocess
import tempfile
import time
from pathlib import Path

import numpy as np

from . import config, ollama, textes
from .graphe import Graphe

TAILLE_CIBLE = 900
TAILLE_MAX = 1000
CHEVAUCHEMENT = 150
TAILLE_MIN = 60
LOT = 64


# ---------------------------------------------------------------------- outils
def sha256(chemin: Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def nom_fichier(doc_id: str) -> str:
    return re.sub(r"[^a-z0-9.-]", "_", doc_id)


def decouper(texte: str) -> list[str]:
    """Passages d'environ 800 à 1 000 caractères, chevauchement de 150, coupés à une fin de
    phrase ou de ligne si possible, sinon à un espace."""
    texte = texte.strip()
    if len(texte) <= TAILLE_MAX:
        return [texte] if len(texte) >= TAILLE_MIN else []
    morceaux, debut = [], 0
    while debut < len(texte):
        fin = min(debut + TAILLE_MAX, len(texte))
        if fin < len(texte):
            zone = texte[debut + 700:fin]
            coupe = max(zone.rfind(". "), zone.rfind("\n"))
            if coupe < 0:
                coupe = zone.rfind(" ")
            if coupe >= 0:
                fin = debut + 700 + coupe + 1
        morceau = texte[debut:fin].strip()
        if len(morceau) >= TAILLE_MIN:
            morceaux.append(morceau)
        if fin >= len(texte):
            break
        suivant = fin - CHEVAUCHEMENT
        espace = texte.find(" ", suivant, fin)
        debut = espace + 1 if espace >= 0 else suivant
    return morceaux


def connexion(dossier: Path | None = None) -> sqlite3.Connection:
    dossier = dossier or config.INDEX
    dossier.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(dossier / "index.sqlite")
    c.executescript("""
        CREATE TABLE IF NOT EXISTS documents (
            doc_id TEXT PRIMARY KEY, sha256 TEXT, pages INTEGER, passages INTEGER,
            statut TEXT, maj TEXT);
        CREATE TABLE IF NOT EXISTS passages (
            id INTEGER PRIMARY KEY, doc_id TEXT, page INTEGER, rang INTEGER, texte TEXT);
        CREATE INDEX IF NOT EXISTS passages_doc ON passages(doc_id, rang);
        CREATE VIRTUAL TABLE IF NOT EXISTS passages_fts USING fts5(
            texte, content='passages', content_rowid='id',
            tokenize='unicode61 remove_diacritics 2');
        CREATE TRIGGER IF NOT EXISTS passages_fts_ajout AFTER INSERT ON passages BEGIN
            INSERT INTO passages_fts(rowid, texte) VALUES (new.id, new.texte);
        END;
        CREATE TRIGGER IF NOT EXISTS passages_fts_retrait AFTER DELETE ON passages BEGIN
            INSERT INTO passages_fts(passages_fts, rowid, texte) VALUES ('delete', old.id, old.texte);
        END;
        CREATE TRIGGER IF NOT EXISTS passages_fts_modif AFTER UPDATE ON passages BEGIN
            INSERT INTO passages_fts(passages_fts, rowid, texte) VALUES ('delete', old.id, old.texte);
            INSERT INTO passages_fts(rowid, texte) VALUES (new.id, new.texte);
        END;
    """)
    # Table plein texte absente ou incomplète (index construit avant elle) : on la remplit
    # depuis les passages déjà indexés.
    n_passages = c.execute("SELECT count(*) FROM passages").fetchone()[0]
    n_fts = c.execute("SELECT count(*) FROM passages_fts_docsize").fetchone()[0]
    if n_fts != n_passages:
        c.execute("INSERT INTO passages_fts(passages_fts) VALUES ('rebuild')")
        c.commit()
    return c


# ---------------------------------------------------------------------- mots-clés
MOTS_VIDES = frozenset("""
a à afin ai aie ainsi alors au aucun aussi autre aux avec avoir ayant c ça car ce ceci cela celle celles
celui ces cet cette chaque chez ci comme comment d dans de des desquels dont du elle elles en encore
entre est et étaient était été être eu eux fait faire font il ils j je l la laquelle le lequel les
lesquels leur leurs lui m ma mais me même mêmes mes moi mon n ne ni non nos notre nous on ont ou où
par pas peu peut peuvent plus pour pourquoi qu quand que quel quelle quelles quels qui quoi s sa sans
se ses si sinon soit son sont sous sur t ta te tes toi ton tous tout toute toutes très tu un une
vers vos votre vous y
about above after again against all also am an and any are as at be because been before being
below between both but by can could did do does doing down during each few for from further had
has have having he her here hers him his how i if in into is it its itself just me more most my
no nor not of off on once only or other our out over own same she should so some such than that
the their them then there these they this those through to too under until up very was we were
what when where which while who whom why will with would you your
""".split())


def requete_mots_cles(question: str) -> str | None:
    """Requête FTS5 : les mots de la question sans les mots vides français et anglais, en OU."""
    mots = [m for m in re.findall(r"\w+", question.lower())
            if len(m) >= 2 and m not in MOTS_VIDES and not m.isdigit()]
    mots = list(dict.fromkeys(mots))
    return " OR ".join(f'"{m}"' for m in mots) if mots else None


# ---------------------------------------------------------------------- textes
def textes_document(g: Graphe, doc_id: str, empreinte: str | None = None) -> dict | None:
    """Texte page par page d'un document, depuis le cache si le sha256 n'a pas changé."""
    chemin = g.chemin_document(doc_id)
    if chemin is None or chemin.suffix.lower() not in config.EXTENSIONS:
        return None
    empreinte = empreinte or sha256(chemin)
    cache = config.INDEX / "textes" / (nom_fichier(doc_id) + ".json")
    if cache.exists():
        d = json.loads(cache.read_text(encoding="utf-8"))
        if d.get("sha256") == empreinte:
            return d
    pages = textes.extraire(chemin)
    d = {"doc_id": doc_id, "sha256": empreinte, "pages": pages,
         "ignorer": {str(i): r for i, r in textes.pages_a_ignorer(pages).items()},
         "texte": textes.a_du_texte(pages)}
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    return d


def convertir_pptx(g: Graphe, doc_id: str, empreinte: str) -> Path | None:
    """Convertit un .pptx en PDF (LibreOffice sans interface) pour l'ouvrir à la diapositive."""
    chemin = g.chemin_document(doc_id)
    cible = config.INDEX / "pdf" / (nom_fichier(doc_id) + ".pdf")
    marque = cible.with_suffix(".sha256")
    if cible.exists() and marque.exists() and marque.read_text().strip() == empreinte:
        return cible
    soffice = shutil.which("soffice")
    if not soffice:
        return None
    cible.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        profil = Path(tmp) / "profil"
        subprocess.run([soffice, f"-env:UserInstallation=file://{profil}", "--headless",
                        "--convert-to", "pdf", "--outdir", tmp, str(chemin)],
                       check=True, capture_output=True, timeout=600)
        sortie = Path(tmp) / (chemin.stem + ".pdf")
        shutil.move(sortie, cible)
    marque.write_text(empreinte)
    return cible


def fichier_a_servir(g: Graphe, doc_id: str) -> Path | None:
    """Fichier envoyé par /docs : le PDF lui-même, ou la conversion d'un .pptx."""
    chemin = g.chemin_document(doc_id)
    if chemin is None:
        return None
    if chemin.suffix.lower() == ".pdf":
        return chemin
    if chemin.suffix.lower() == ".pptx":
        cible = config.INDEX / "pdf" / (nom_fichier(doc_id) + ".pdf")
        return cible if cible.exists() else None
    return None


# ---------------------------------------------------------------------- indexation
def documents_a_indexer(g: Graphe) -> list[str]:
    ids = []
    for d in g.documents():
        if d.get("text_layer") is False:
            continue  # scannés : pas d'OCR (décision du 2026-12-06)
        if not d.get("path", "").lower().endswith(config.EXTENSIONS):
            continue
        if g.chemin_document(d["id"]) is None:
            continue
        ids.append(d["id"])
    return sorted(ids)


def passages_document(g: Graphe, d: dict) -> list[tuple[int, str]]:
    ignorer = {int(i) for i in d["ignorer"]}
    res = []
    for i, page in enumerate(d["pages"]):
        if i in ignorer:
            continue
        for morceau in decouper(page):
            res.append((i + 1, morceau))
    return res


def indexer(g: Graphe | None = None, journal=print, forcer: bool = False) -> dict:
    g = g or Graphe()
    c = connexion()
    vect = config.INDEX / "vecteurs"
    vect.mkdir(parents=True, exist_ok=True)
    a_faire = documents_a_indexer(g)
    connus = {r[0]: (r[1], r[4]) for r in c.execute("SELECT * FROM documents")}
    bilan = {"documents": len(a_faire), "retraites": 0, "inchanges": 0, "sans_texte": [],
             "passages_nouveaux": 0, "retires": [], "ecarts_sha256": [], "duree_s": 0.0}
    t0 = time.time()
    for n, doc_id in enumerate(a_faire, 1):
        chemin = g.chemin_document(doc_id)
        empreinte = sha256(chemin)
        if empreinte != g.noeuds[doc_id].get("sha256"):
            bilan["ecarts_sha256"].append(doc_id)
        if chemin.suffix.lower() == ".pptx":
            convertir_pptx(g, doc_id, empreinte)
        npy = vect / (nom_fichier(doc_id) + ".npy")
        if not forcer and connus.get(doc_id, (None,))[0] == empreinte and \
                (npy.exists() or connus[doc_id][1] == "sans-texte"):
            bilan["inchanges"] += 1
            continue
        d = textes_document(g, doc_id, empreinte)
        c.execute("DELETE FROM passages WHERE doc_id = ?", (doc_id,))
        if not d["texte"]:
            c.execute("INSERT OR REPLACE INTO documents VALUES (?,?,?,?,?,datetime('now'))",
                      (doc_id, empreinte, len(d["pages"]), 0, "sans-texte"))
            npy.unlink(missing_ok=True)
            bilan["sans_texte"].append(doc_id)
            c.commit()
            continue
        morceaux = passages_document(g, d)
        etiquette = g.label(doc_id)
        vecteurs = []
        for i in range(0, len(morceaux), LOT):
            lot = [f"{etiquette}\n{t}" for _, t in morceaux[i:i + LOT]]
            vecteurs.append(ollama.embed(lot, keep_alive="10m"))
        m = np.vstack(vecteurs) if vecteurs else np.zeros((0, 1024), np.float32)
        np.save(npy, m.astype(np.float32))
        c.executemany("INSERT INTO passages (doc_id, page, rang, texte) VALUES (?,?,?,?)",
                      [(doc_id, p, r, t) for r, (p, t) in enumerate(morceaux)])
        c.execute("INSERT OR REPLACE INTO documents VALUES (?,?,?,?,?,datetime('now'))",
                  (doc_id, empreinte, len(d["pages"]), len(morceaux), "ok"))
        c.commit()
        bilan["retraites"] += 1
        bilan["passages_nouveaux"] += len(morceaux)
        journal(f"[{n}/{len(a_faire)}] {etiquette[:60]} : {len(d['pages'])} pages, "
                f"{len(morceaux)} passages ({time.time() - t0:.0f} s)")
    # Documents retirés du graphe, ou exclus depuis : on les enlève de l'index.
    for doc_id in set(connus) - set(a_faire):
        c.execute("DELETE FROM passages WHERE doc_id = ?", (doc_id,))
        c.execute("DELETE FROM documents WHERE doc_id = ?", (doc_id,))
        (vect / (nom_fichier(doc_id) + ".npy")).unlink(missing_ok=True)
        bilan["retires"].append(doc_id)
    c.commit()
    indexer_concepts(g)
    bilan["duree_s"] = round(time.time() - t0, 1)
    bilan["passages_total"] = c.execute("SELECT count(*) FROM passages").fetchone()[0]
    c.close()
    return bilan


def texte_concept(g: Graphe, cid: str) -> str:
    n = g.noeuds[cid]
    return ". ".join(x for x in [n["label"], ", ".join(n.get("aliases", [])),
                                 n.get("description", "")] if x)


def indexer_concepts(g: Graphe) -> None:
    ids = sorted(g.par_type["concept"])
    textes_c = [texte_concept(g, c) for c in ids]
    empreinte = hashlib.sha256("\n".join(textes_c).encode()).hexdigest()
    meta = config.INDEX / "concepts.json"
    if meta.exists() and json.loads(meta.read_text()).get("sha256") == empreinte and \
            (config.INDEX / "concepts.npy").exists():
        return
    v = np.vstack([ollama.embed(textes_c[i:i + LOT], keep_alive="10m")
                   for i in range(0, len(textes_c), LOT)])
    np.save(config.INDEX / "concepts.npy", v.astype(np.float32))
    meta.write_text(json.dumps({"sha256": empreinte, "ids": ids}, ensure_ascii=False))


# ---------------------------------------------------------------------- lecture
class Index:
    """Index en mémoire : matrice des passages et des concepts."""

    def __init__(self, dossier: Path | None = None):
        self.dossier = dossier or config.INDEX
        c = connexion(self.dossier)
        lignes = c.execute("SELECT doc_id, page, texte, id FROM passages ORDER BY doc_id, rang").fetchall()
        statuts = c.execute("SELECT doc_id, statut, passages FROM documents ORDER BY doc_id").fetchall()
        c.close()
        self.doc = [r[0] for r in lignes]
        self.page = np.asarray([r[1] for r in lignes], dtype=np.int32)
        self.texte = [r[2] for r in lignes]
        self.position = {r[3]: i for i, r in enumerate(lignes)}     # id SQLite -> rang en mémoire
        blocs = []
        for doc_id, statut, nb in statuts:
            if statut == "ok" and nb:
                m = np.load(self.dossier / "vecteurs" / (nom_fichier(doc_id) + ".npy"))
                if len(m) != nb:
                    raise RuntimeError(f"index incohérent pour {doc_id} : {len(m)} ≠ {nb}")
                blocs.append(m)
        self.m = np.vstack(blocs) if blocs else np.zeros((0, 1024), np.float32)
        if len(self.m) != len(self.doc):
            raise RuntimeError("index incohérent : relancer scripts/indexer.py")
        self.par_page: dict[tuple[str, int], list[int]] = {}
        self.par_doc: dict[str, list[int]] = {}
        for i, (d, p) in enumerate(zip(self.doc, self.page)):
            self.par_page.setdefault((d, int(p)), []).append(i)
            self.par_doc.setdefault(d, []).append(i)
        meta = self.dossier / "concepts.json"
        if meta.exists():
            self.concepts_ids = json.loads(meta.read_text())["ids"]
            self.concepts_m = np.load(self.dossier / "concepts.npy")
        else:
            self.concepts_ids, self.concepts_m = [], np.zeros((0, 1024), np.float32)

    def __len__(self):
        return len(self.doc)

    def scores(self, q: np.ndarray) -> np.ndarray:
        return self.m @ q

    def documents(self) -> set[str]:
        return set(self.par_doc)

    def mots_cles(self, question: str, n: int = 30, document: str | None = None) -> list[int]:
        """Les n meilleurs passages par mots-clés (BM25 de FTS5), sous forme de rangs en mémoire."""
        requete = requete_mots_cles(question)
        if not requete:
            return []
        c = sqlite3.connect(f"file:{self.dossier / 'index.sqlite'}?mode=ro", uri=True)
        try:
            if document:
                lignes = c.execute(
                    "SELECT f.rowid FROM passages_fts f JOIN passages p ON p.id = f.rowid "
                    "WHERE passages_fts MATCH ? AND p.doc_id = ? ORDER BY bm25(passages_fts) LIMIT ?",
                    (requete, document, n)).fetchall()
            else:
                lignes = c.execute("SELECT rowid FROM passages_fts WHERE passages_fts MATCH ? "
                                   "ORDER BY bm25(passages_fts) LIMIT ?", (requete, n)).fetchall()
        except sqlite3.OperationalError:     # table absente (index très ancien) : pas de mots-clés
            return []
        finally:
            c.close()
        return [self.position[r[0]] for r in lignes if r[0] in self.position]


_INDEX: Index | None = None


def charger(recharger: bool = False) -> Index:
    global _INDEX
    if _INDEX is None or recharger:
        _INDEX = Index()
    return _INDEX
