# -*- coding: utf-8 -*-
"""
Analyse du site officiel de l'ESSAI (données collectées le 28/09/2026).
Entrées : actualites.json, pages.json, evenements.json, recherche_stage.json
Sorties : actualites_categorisees.csv + indicateurs imprimés en console.
Usage   : python3 analyse_site_essai.py [dossier_des_donnees]
"""
import json, re, sys
from collections import Counter
from pathlib import Path
import pandas as pd

SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()  # dossier contenant les fichiers .json
OUT = Path(__file__).resolve().parent
pd.set_option("display.width", 220, "display.max_colwidth", 110, "display.max_rows", 400)

AR = re.compile(r"[؀-ۿ]")
YEAR4 = re.compile(r"(?<!\d)(20[0-3]\d)(?!\d)")
YEAR_PAIR = re.compile(r"(?<!\d)(\d{2})[ \-_/](\d{2})(?!\d)")  # « 24-25 », « 25 26 »


def years_in(s):
    """Années citées dans un texte : 2025 et formes courtes 24-25 / 25 26."""
    s = str(s or "")
    ys = {int(y) for y in YEAR4.findall(s)}
    for a, b in YEAR_PAIR.findall(s):
        a, b = int(a), int(b)
        if 15 <= a <= 35 and b == a + 1:
            ys |= {2000 + a, 2000 + b}
    return ys


def slug_years(url):
    last = str(url).rstrip("/").split("/")
    last = last[-2] if last[-1] == "file" else last[-1]
    return years_in(last.replace("-", " "))


# ------------------------------------------------------------------ actualités
A = pd.DataFrame(json.load(open(SRC / "actualites.json", encoding="utf-8")))
A["date"] = pd.to_datetime(A["date_publication"])
A["annee"] = A["date"].dt.year
A["mois"] = A["date"].dt.month
A["annee_univ"] = A["date"].apply(lambda d: f"{d.year}-{d.year+1}" if d.month >= 9 else f"{d.year-1}-{d.year}")
A["titre_arabe"] = A["titre"].apply(lambda t: bool(AR.search(t)))


def support(r):
    """Où se trouve l'information : image, pièce jointe, texte, rien."""
    m, pj, im = r.nb_mots, r.nb_pieces_jointes, r.nb_images
    if pj == 0 and m <= 3:
        return "Image seule" if im > 0 else "Vide"
    if pj > 0 and m < 60:
        return "Pièce(s) jointe(s)"
    return "Texte"


A["support"] = A.apply(support, axis=1)

RULES = [  # ordre = priorité
    ("Vie institutionnelle (condoléances…)", r"condol|تعزية|félicitation"),
    ("Vie de l'école, élections & événements", r"experts de l'essai|santé mentale|مساعدة نفسية|تضامن|تضامنية"),
    ("Examens & résultats", r"examen|émargement|emargement|directives|smart exam|résultat|surveillant|session de rattrapage"),
    ("Ateliers, stages & PFE (procédures)", r"atelier"),
    ("Rattrapages & changements de séances", r"rattrapage|séance supplémentaire|seance supplementaire|anticipation|permutation|répartition des séances|séances de rattrapages"),
    ("Calendriers, EDT, salles & groupes", r"\bedt\b|emploi du temps|emplois du temps|salle|calendrier universitaire|période 3|répartition des étudiants"),
    ("Bourses, mobilité & appels à candidatures", r"bourse|experts"),
    ("Offres (emploi, stage, sujets PFE)", r"offre|recrut|poste |job|sujet|pfe book|catalogue|^pfe |remaining pfe|linedata|kartesy|quant|emploi|proposition"),
    ("Ateliers, stages & PFE (procédures)", r"stage|pfe|convention"),
    ("Inscription, frais & administratif", r"inscription|paiement|tranche|frais|duplicata|documents administratifs|formulaires|obtention du diplôme|aide sociale|rentrée|المصادقة"),
    ("Absences, discipline & sanitaire", r"absence|certificat médical|pass vaccinal|protocole|sanitaire|covid|كوفيد|الوقاية"),
    ("Numérique & enseignement à distance", r"distance|\bead\b|ead\b|google workspace|compte|espace étudiant|uvt|site web"),
    ("Organisation pédagogique (modules, langues)", r"techniques de communication|actuariat|business intelligence|machine learning|module|\btd\b|\btp\b|delf|toeic|anglais|business plan|modèles linéaires|economie internationale|évaluation des modules|filière"),
    ("Bourses, mobilité & appels à candidatures", r"bourse|mobilit|erasmus|candidature|prix|جائزة|منح|mitacs|laplace|canada|québec|professeurs invités|experts|tdr|compétition|concours|ingénieure|double dipl|doubles dipl|مسابقة|البطولة|الترشح"),
    ("Vie de l'école, élections & événements", r"open doors|journée|événement|evènement|winter school|cérémonie|retour en images|affiche|conférence|intégration|انتخاب|élection|mercredi|biblioth|enquête"),
    ("Enseignants & recherche (administratif)", r"enseignant|chercheur|habilitation|recherche|تأهيل|المدرسين|الأساتذة|الباحثين|انتداب|التقاعد|تدريس|النشر|اللجان|منشور|الاستشارة|الطلبة الدوليين|subvention|colloque|cairn|elsevier"),
]


def categorie(t):
    tl = t.lower()
    for name, pat in RULES:
        if re.search(pat, tl):
            return name
    return "Autres / non précisé"


A["categorie_analyse"] = A["titre"].apply(categorie)


def public(t):
    tl = t.lower()
    if re.search(r"enseignant|المدرسين|الأساتذة", tl):
        return "Enseignants"
    tags = [y for y, p in [("1A", r"1(è|e)re|1 et 2|premi"), ("2A", r"2(è|e)me|1 et 2|deuxi"), ("3A", r"3(è|e)me|troisi")] if re.search(p, tl)]
    if tags:
        return "+".join(tags)
    if re.search(r"tous les él|tous les étudiants|attention de tous|à tous les|élèves-ingénieurs|élèves ingénieurs|étudiants", tl):
        return "Tous les élèves"
    return "Non précisé"


A["public_vise"] = A["titre"].apply(public)

STUDENT_CATS = {
    "Examens & résultats", "Ateliers, stages & PFE (procédures)", "Rattrapages & changements de séances",
    "Calendriers, EDT, salles & groupes", "Inscription, frais & administratif", "Absences, discipline & sanitaire",
    "Organisation pédagogique (modules, langues)", "Numérique & enseignement à distance",
}
A["avis_etudiants"] = A["categorie_analyse"].isin(STUDENT_CATS) & (A["public_vise"] != "Enseignants")


# pièces jointes : documents « écrasés » d'une année sur l'autre
def doc_remplace(r):
    names = " | ".join(r.pieces_jointes)
    ny = years_in(names)
    if not ny:
        return False
    ty = years_in(r.texte)
    if ty:
        return max(ny) > max(ty)
    return max(ny) > r.annee + 1  # ex. note publiée en 2024 qui pointe aujourd'hui vers un document « 2025-2026 »


A["doc_lie_remplace"] = A.apply(doc_remplace, axis=1)

rows = []
for _, r in A.iterrows():
    for n, u in zip(r.pieces_jointes, r.pieces_jointes_urls):
        rows.append({"id": r["id"], "date": r["date"], "nom": n, "url": u, "annees_nom": years_in(n), "annees_slug": slug_years(u)})
PJ = pd.DataFrame(rows)
PJ["slot_reutilise"] = PJ.apply(lambda x: bool(x.annees_nom and x.annees_slug and max(x.annees_nom) > max(x.annees_slug)), axis=1)

# doublons : même titre publié deux fois en moins de 24 h
A["titre_norm"] = A["titre"].str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
dup_ids = set()
for _, g in A.groupby("titre_norm"):
    if len(g) > 1:
        d = g.sort_values("date")
        gaps = d["date"].diff().dt.days
        for (i, gap), prev in zip(zip(d.index, gaps), [None] + list(d.index[:-1])):
            if pd.notna(gap) and gap <= 1:
                dup_ids |= {d.loc[i, "id"], d.loc[prev, "id"]}
A["doublon_24h"] = A["id"].isin(dup_ids)

# jour de la semaine des séances de rattrapage annoncées (date lue dans le titre)
MOIS = {"janvier": 1, "février": 2, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7,
        "août": 8, "aout": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12, "decembre": 12}
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
seances = []
for _, r in A[A["categorie_analyse"] == "Rattrapages & changements de séances"].iterrows():
    for src in [r.titre] + list(r.pieces_jointes):
        pat = r"((?:\d{1,2}\s*(?:,|et)\s*)*\d{1,2})\s+(janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre)\s*(20\d\d)"
        for jours, mo, an in re.findall(pat, src.lower()):
            for j in re.findall(r"\d{1,2}", jours):
                try:
                    seances.append(pd.Timestamp(int(an), MOIS[mo], int(j)))
                except ValueError:
                    pass
seances = sorted(set(seances))

# préavis : délai entre la publication d'un avis de séance et la première séance annoncée dans son titre
preavis = []
PAT_DATE = r"((?:\d{1,2}\s*(?:,|et)\s*)*\d{1,2})\s+(janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre|decembre)\s*(20\d\d)"
for _, r in A[A["categorie_analyse"] == "Rattrapages & changements de séances"].iterrows():
    m = re.search(PAT_DATE, r.titre.lower())
    if m:
        j = int(re.findall(r"\d{1,2}", m.group(1))[0])
        d = pd.Timestamp(int(m.group(3)), MOIS[m.group(2)], j)
        preavis.append({"id": r["id"], "publie": r["date"].normalize(), "seance": d, "jours": (d - r["date"].normalize()).days})
preavis = pd.DataFrame(preavis)

# ------------------------------------------------------------------ pages / événements / recherche
P = pd.DataFrame(json.load(open(SRC / "pages.json", encoding="utf-8")))
P["annee_max_texte"] = P["texte"].apply(lambda s: max(years_in(s), default=None))
P["annee_max_docs"] = P["documents"].apply(lambda L: max(years_in(" ".join(L)), default=None))
E = pd.DataFrame(json.load(open(SRC / "evenements.json", encoding="utf-8")))
E["debut"] = pd.to_datetime(E["date_debut"], format="mixed")
R = pd.DataFrame(json.load(open(SRC / "recherche_stage.json", encoding="utf-8")))


def type_url(u):
    if "/documents-utiles/" in u:
        return "Document"
    if "/evenements/" in u:
        return "Événement"
    if "/nos-actualites/" in u:
        return "Actualité"
    if "/equipe-enseignante/" in u:
        return "Fiche équipe enseignante"
    return "Page"


R["type"] = R["url"].apply(type_url)

# taxonomie documentaire du site (dossiers de /documents-utiles/)
urls = list(PJ["url"]) + [d for L in P["documents"] for d in L]
cats = Counter()
for u in urls:
    m = re.search(r"/documents-utiles/(.+?)/\d+-", u)
    if m:
        cats[m.group(1)] += 1

# ------------------------------------------------------------------ sorties
if __name__ == "__main__":
    n = len(A)
    print(f"=== ACTUALITÉS : {n} publications du {A.date.min():%d/%m/%Y} au {A.date.max():%d/%m/%Y}")
    print(A.groupby("annee").size().to_string())
    print("\n-- par année universitaire\n", A.groupby("annee_univ").size().to_string())
    print("\n-- saisonnalité (mois, toutes années)\n", A.groupby("mois").size().to_string())

    print("\n=== SUPPORT DE L'INFORMATION (toutes)")
    print(A["support"].value_counts().to_string(), "\n", (A["support"].value_counts(normalize=True) * 100).round(1).to_string())
    recent = A[A["date"] >= "2025-09-01"]
    print(f"\n-- depuis le 01/09/2025 (n={len(recent)})")
    print(recent["support"].value_counts().to_string(), "\n", (recent["support"].value_counts(normalize=True) * 100).round(1).to_string())
    avis = A[A["avis_etudiants"]]
    print(f"\n-- avis destinés aux élèves (n={len(avis)})\n", (avis["support"].value_counts(normalize=True) * 100).round(1).to_string())
    avis_r = recent[recent["avis_etudiants"]]
    print(f"\n-- avis élèves depuis 01/09/2025 (n={len(avis_r)})\n", avis_r["support"].value_counts().to_string(), "\n", (avis_r["support"].value_counts(normalize=True) * 100).round(1).to_string())
    tx = A[A["support"] == "Texte"]
    print(f"\n-- publications en texte substantiel (n={len(tx)}), par catégorie\n", tx["categorie_analyse"].value_counts().to_string())

    print("\n=== CATÉGORIES (toutes)")
    print(A["categorie_analyse"].value_counts().to_string())
    print(f"\n-- catégories depuis le 01/09/2025 (n={len(recent)})")
    print(recent["categorie_analyse"].value_counts().to_string())
    print("\n-- public visé (toutes)\n", A["public_vise"].value_counts().to_string())
    print(f"\n-- titres avec arabe : {A.titre_arabe.sum()} ({A.titre_arabe.mean()*100:.1f} %)")
    print(A[A.titre_arabe]["categorie_analyse"].value_counts().to_string())

    sept = A[(A.date >= "2026-09-01")]
    print(f"\n=== RENTRÉE 2026 : {len(sept)} publications du 01/09 au 28/09/2026 ; supports :", sept.support.value_counts().to_dict())
    ops = A[A.categorie_analyse.isin(["Calendriers, EDT, salles & groupes", "Rattrapages & changements de séances", "Examens & résultats"])]
    ops_hors_proc = ops[~ops.titre.str.contains("SMART EXAM|procédures examens|processus d'examen", case=False)]
    print(f"\n=== AVIS OPÉRATIONNELS (EDT, rattrapages, examens hors notes de procédure) : {len(ops_hors_proc)} ; par année :", ops_hors_proc.groupby("annee").size().to_dict())
    print("\n-- support par catégorie (avis élèves)\n", pd.crosstab(avis.categorie_analyse, avis.support).to_string())
    print("\n=== DOUBLONS (même titre publié 2 fois en < 24 h)")
    print(A[A.doublon_24h][["id", "date_publication", "titre"]].to_string(index=False))
    print("\n=== DOCUMENTS REMPLACÉS : publications dont le document lié porte une année postérieure à la publication")
    print(A[A.doc_lie_remplace][["id", "date_publication", "titre"]].to_string(index=False))
    for _, r in A[A.doc_lie_remplace].iterrows():
        print("   ", r["id"], "| texte:", r.texte.replace("\n", " ")[:90], "| PJ actuelles:", r.pieces_jointes)
    print(f"\n=== EMPLACEMENTS RÉUTILISÉS : {PJ[PJ.slot_reutilise].url.nunique()} URL de documents dont le nom affiché est plus récent que l'URL")
    print(PJ[PJ.slot_reutilise].drop_duplicates("url")[["nom", "url"]].to_string(index=False))
    multi = PJ.groupby("url")["date"].apply(lambda s: s.dt.year.nunique())
    print(f"\n-- URL de documents citées dans des publications d'années différentes : {(multi > 1).sum()}")

    print("\n=== OFFRES (emploi, stage, sujets PFE) par année")
    off = A[A.categorie_analyse == "Offres (emploi, stage, sujets PFE)"]
    print(off.groupby("annee").size().to_string())
    print(off["support"].value_counts().to_string())

    print("\n=== RATTRAPAGES : dates de séances lues dans les titres/PJ :", len(seances))
    print(Counter(JOURS[d.weekday()] for d in seances))
    print([f"{d:%a %d/%m/%Y}" for d in seances])

    print("\n=== PRÉAVIS des avis de séances (jours entre publication et séance) : n =", len(preavis))
    print(preavis.sort_values("publie").to_string(index=False))
    print("médiane :", preavis.jours.median(), "| min :", preavis.jours.min(), "| max :", preavis.jours.max(), "| ≤ 3 j :", (preavis.jours <= 3).sum())

    print("\n=== PAGES :", len(P))
    print(P[["rubrique", "titre", "nb_mots", "nb_documents", "annee_max_texte", "annee_max_docs"]].to_string(index=False))
    print("\n=== ÉVÉNEMENTS :", len(E), "| dernier :", E.debut.max())
    print(E.groupby(E.debut.dt.year).size().to_string())
    print("sans description :", (E["description"].fillna("").str.strip() == "").sum())
    print("\n=== RECHERCHE « stage » :", len(R), "résultats")
    print(R["type"].value_counts().to_string())
    print("premier résultat daté 2026 au rang :", R[R.date_creation.astype(str).str.startswith("2026")]["rang"].min())
    print("rangs 1-29 : types", R[R.rang <= 29]["type"].value_counts().to_dict(), "| dates", R[R.rang <= 29]["date_creation"].replace("", "sans date").value_counts().to_dict())

    print("\n=== TAXONOMIE /documents-utiles/")
    for k, v in sorted(cats.items(), key=lambda x: -x[1]):
        print(f"{v:4d}  {k}")

    cols = ["id", "date_publication", "annee_univ", "titre", "categorie_analyse", "public_vise", "support",
            "nb_mots", "nb_pieces_jointes", "nb_images", "titre_arabe", "doublon_24h", "doc_lie_remplace", "url"]
    A[cols].sort_values("date_publication", ascending=False).to_csv(OUT / "actualites_categorisees.csv", index=False, encoding="utf-8-sig")
    print("\nFichier écrit :", OUT / "actualites_categorisees.csv")
