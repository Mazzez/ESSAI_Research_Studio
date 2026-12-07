"""Extraction du texte page par page (PDF avec PyMuPDF, PPTX avec python-pptx).

Le texte extrait est une donnée : il n'est jamais exécuté, et la page web l'assainit
avant tout affichage.

Réparations :
- accents détachés des polys LaTeX compilés sans fontenc T1 (« d´ependance ») : règle du
  relais docling de la tour (/usr/local/lib/tour/docling-relais/accents.py), adaptée au
  texte brut : le ^ ASCII n'est pas touché (formules, code), seuls les glyphes d'accent
  isolés le sont ;
- ligatures typographiques (ﬁ, ﬂ…) ;
- pages de plan Beamer répétées : repérées (la première est gardée), pour ne pas les indexer ;
- diapositives « en cascade » (\\pause) : une page entièrement reprise par la suivante
  n'est pas indexée, la suivante la contient.
"""
import re
import unicodedata
from pathlib import Path

COMBINANT = {"´": "́", "`": "̀", "ˆ": "̂", "¨": "̈", "¸": "̧"}
VOYELLES = "aeiouyAEIOUYı"
_ACCENT = re.compile(r"([´`ˆ¨]) ?([" + VOYELLES + r"])|¸ ?([cC])|([cC])¸")
_I_SANS_POINT = re.compile(r"ı(?=[̀-ͯ])|(?<=[̀-ͯ])ı")
LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl", "ﬅ": "st", "ﬆ": "st"}
LONGUEUR_MIN_REPETITION = 40


def _remplace(m: re.Match) -> str:
    if m.group(3) or m.group(4):  # cédille, avant (relais docling) ou après le c (PyMuPDF)
        return (m.group(3) or m.group(4)) + COMBINANT["¸"]
    lettre = "i" if m.group(2) == "ı" else m.group(2)
    return lettre + COMBINANT[m.group(1)]


def repare_accents(texte: str) -> str:
    t = _ACCENT.sub(_remplace, texte)
    t = _I_SANS_POINT.sub("i", t)
    return unicodedata.normalize("NFC", t)


def nettoie(texte: str) -> str:
    for a, b in LIGATURES.items():
        texte = texte.replace(a, b)
    texte = texte.replace("\x00", "").replace("\r", "\n")
    texte = repare_accents(texte)
    texte = re.sub(r"[ \t ]+", " ", texte)
    texte = re.sub(r" *\n *", "\n", texte)
    texte = re.sub(r"\n{3,}", "\n\n", texte)
    return texte.strip()


def _cle_repetition(page: str) -> str:
    """Clé d'une page sans les chiffres (numéros de page, dates des pieds de page Beamer)."""
    t = unicodedata.normalize("NFKD", page.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[0-9/]+", " ", t)).strip()


def pages_a_ignorer(pages: list[str]) -> dict[int, str]:
    """Indices (0 = 1re page) des pages à ne pas indexer, avec la raison."""
    ignorer: dict[int, str] = {}
    vues = set()
    cles = [_cle_repetition(p) for p in pages]
    for i, cle in enumerate(cles):
        if len(cle) < LONGUEUR_MIN_REPETITION:
            continue
        if cle in vues:
            ignorer[i] = "répétée"
        else:
            vues.add(cle)
    for i in range(len(cles) - 1):
        if i in ignorer or len(cles[i]) < LONGUEUR_MIN_REPETITION:
            continue
        if cles[i] != cles[i + 1] and cles[i] in cles[i + 1]:
            ignorer[i] = "reprise par la suivante"
    return ignorer


def extraire_pdf(chemin: Path) -> list[str]:
    import pymupdf
    with pymupdf.open(chemin) as doc:
        return [nettoie(page.get_text("text")) for page in doc]


def _textes_forme(forme) -> list[str]:
    morceaux = []
    if getattr(forme, "shape_type", None) == 6 and hasattr(forme, "shapes"):  # groupe
        for f in forme.shapes:
            morceaux.extend(_textes_forme(f))
        return morceaux
    if getattr(forme, "has_text_frame", False) and forme.has_text_frame:
        morceaux.append(forme.text_frame.text)
    if getattr(forme, "has_table", False) and forme.has_table:
        for ligne in forme.table.rows:
            morceaux.append(" | ".join(c.text for c in ligne.cells))
    return morceaux


def extraire_pptx(chemin: Path) -> list[str]:
    """Une page par diapositive, dans l'ordre du fichier (masquées comprises : leur numéro
    est celui des preuves du graphe)."""
    from pptx import Presentation
    pres = Presentation(str(chemin))
    pages = []
    for diapo in pres.slides:
        morceaux = []
        for forme in diapo.shapes:
            morceaux.extend(_textes_forme(forme))
        pages.append(nettoie("\n".join(m for m in morceaux if m and m.strip())))
    return pages


def diapositives_masquees(chemin: Path) -> list[int]:
    from pptx import Presentation
    pres = Presentation(str(chemin))
    return [i + 1 for i, d in enumerate(pres.slides) if d._element.get("show") == "0"]


def extraire(chemin: Path) -> list[str]:
    suffixe = chemin.suffix.lower()
    if suffixe == ".pdf":
        return extraire_pdf(chemin)
    if suffixe == ".pptx":
        return extraire_pptx(chemin)
    raise ValueError(f"format non pris en charge : {suffixe}")


def a_du_texte(pages: list[str], seuil: int = 200) -> bool:
    return sum(len(p) for p in pages[:5]) >= seuil or sum(len(p) for p in pages) >= seuil * 3
