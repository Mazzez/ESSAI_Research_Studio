"""Phase 2 : réponses avec citations. Demande l'index et Ollama (gpt-oss-32k, bge-m3-cpu)."""
import asyncio
import json
import re

import httpx

import pytest

from studio import config, index, ollama, rag
from studio.graphe import normalise

QUESTIONS = [
    "Pourquoi l'ACP diagonalise-t-elle la matrice de variance-covariance ?",
    "Comment l'indice de Gini sert-il à choisir les coupures dans un arbre de décision ?",
    "Comment fonctionne le mécanisme d'attention dans un Transformer ?",
]


@pytest.fixture(scope="module")
def idx():
    if not (config.INDEX / "index.sqlite").exists() or ollama.version() is None:
        pytest.skip("index ou Ollama absent")
    return index.Index()


def _verifier_citations(g, res):
    assert res["erreur"] is None, res["erreur"]
    assert res["reponse"].strip()
    cites = res["contexte"]["citations"]
    assert cites
    for c in cites:
        assert c["document"] in g.noeuds and c["document"] not in config.DOCUMENTS_EXCLUS
        assert 1 <= c["page"] <= (g.noeuds[c["document"]].get("pages") or 10**6)
        assert c["url"].endswith(f"#page={c['page']}")
    utilises = rag.citations_utilisees(res["reponse"])
    assert utilises, "aucune citation [n] dans la réponse"
    for n in utilises:
        assert 1 <= n <= len(cites), f"[{n}] ne renvoie à aucun passage"


def test_trois_questions_citations_valides(g, idx):
    ollama.prechauffer("30m")
    for q in QUESTIONS:
        res = asyncio.run(rag.repondre_complet(g, idx, q))
        _verifier_citations(g, res)
        assert res["fin"]["cache"] is False
        print(q, res["fin"]["temps"])


def test_premiers_signes_rapides(g, idx):
    # Modèle chargé : la réflexion commence en moins de 10 s (0,4 à 6 s mesurés le 2026-12-07),
    # le premier mot vient en moins de 20 s.
    ollama.prechauffer("30m")
    res = asyncio.run(rag.repondre_complet(g, idx, "Qu'est-ce que la distance du khi-deux en AFC ?"))
    t = res["fin"]["temps"]
    print(t)
    assert res["reflexion"] and t["reflexion"] < 10, t
    assert t["premier_mot"] < 20, t


def test_question_sur_un_article(g, idx):
    art = g.articles_avec_covers()[0]
    res = asyncio.run(rag.repondre_complet(g, idx, "Quelle méthode cet article utilise-t-il ?", art))
    assert res["erreur"] is None
    assert {c["document"] for c in res["contexte"]["citations"]} == {art}


def test_cache_si_ollama_absent(g, idx, monkeypatch):
    q = QUESTIONS[0]
    assert rag.cle_question(q, modele=config.MODELE_CHAT) in rag.lire_cache()
    monkeypatch.setattr(config, "OLLAMA", "http://127.0.0.1:9")
    res = asyncio.run(rag.repondre_complet(g, idx, q, delai=2))
    assert res["fin"]["cache"] is True and res["contexte"]["cache"] is True
    assert res["reponse"].strip()


def test_concepts_exacts(g, idx):
    q = ollama.embed(["Que mesure l'inertie en ACP ?"], modele=config.MODELE_EMBED_QUESTIONS)[0]
    depart, _ = rag.concepts_depart(g, idx, q, "Que mesure l'inertie en ACP ?")
    assert "concept:acp" in depart


def test_vecteurs_questions_comme_bge_m3():
    if ollama.version() is None:
        pytest.skip("Ollama absent")
    qs = ["Que traduisent les relations quasi-barycentriques en AFC ?",
          "Qu'est-ce que l'erreur out-of-bag d'une forêt aléatoire ?"]
    a = ollama.embed(qs, keep_alive="0")
    b = ollama.embed(qs, modele=config.MODELE_EMBED_QUESTIONS)
    assert ((a * b).sum(axis=1) > 0.999).all()


# ------------------------------------------------- Ollama simulé : réflexion, silence, cache
def _ollama_simule(idx, lignes_chat, pause=0.0):
    vecteur = idx.concepts_m[0].tolist()

    async def flux():
        for d in lignes_chat:
            if d == "pause":
                await asyncio.sleep(pause)
                continue
            yield (json.dumps(d) + "\n").encode()

    def repondre(requete):
        if requete.url.path == "/api/embed":
            return httpx.Response(200, json={"embeddings": [vecteur]})
        corps = json.loads(requete.content)
        assert "num_ctx" not in corps.get("options", {})
        assert corps["think"] == config.MODELES_CHAT[corps["model"]]["think"]
        return httpx.Response(200, content=flux())
    return httpx.AsyncClient(transport=httpx.MockTransport(repondre))


@pytest.fixture
def donnees_temp(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(config, "JOURNAL", tmp_path / "journal.jsonl")
    return tmp_path


SECRET = "RAISONNEMENT-SECRET"


def test_reflexion_jamais_affichee_ni_enregistree(g, idx, donnees_temp):
    lignes = [{"message": {"role": "assistant", "content": "", "thinking": SECRET}, "done": False}] * 3 + [
        {"message": {"role": "assistant", "content": "Réponse [1]."}, "done": False},
        {"message": {"role": "assistant", "content": "", "thinking": SECRET}, "done": True, "eval_count": 9}]
    client = _ollama_simule(idx, lignes)
    sse = []

    async def lire():
        async for s in rag.repondre(g, idx, "Qu'est-ce que l'ACP ?", client=client, modele="gpt-oss-32k"):
            sse.append(s)
    asyncio.run(lire())
    tout = "".join(sse)
    assert "event: reflexion" in tout and tout.count("event: reflexion") == 1
    assert SECRET not in tout
    assert "Réponse [1]." in tout
    for f in donnees_temp.rglob("*"):
        if f.is_file():
            assert SECRET not in f.read_text(encoding="utf-8"), f
    cache = rag.lire_cache()
    assert list(cache) == [rag.cle_question("Qu'est-ce que l'ACP ?", modele="gpt-oss-32k")]
    assert cache[next(iter(cache))]["modele"] == "gpt-oss-32k"
    journal = [json.loads(x) for x in config.JOURNAL.read_text(encoding="utf-8").splitlines()]
    assert journal[-1]["modele"] == "gpt-oss-32k" and journal[-1]["temps"]["reflexion"] is not None


def test_silence_pendant_la_reflexion_sert_le_cache(g, idx, donnees_temp):
    q = "Qu'est-ce que l'ACP ?"
    asyncio.run(rag.enregistrer_cache(rag.cle_question(q, modele="gpt-oss-32k"), {
        "modele": "gpt-oss-32k", "question": q, "document": None, "date": "2026-12-07T06:00:00+01:00",
        "reponse": "Réponse enregistrée [1].", "contexte": {"concepts": [], "citations": []}, "temps": {}}))
    lignes = [{"message": {"role": "assistant", "content": "", "thinking": SECRET}, "done": False}, "pause",
              {"message": {"role": "assistant", "content": "trop tard"}, "done": False}]
    client = _ollama_simule(idx, lignes, pause=5)
    res = asyncio.run(rag.repondre_complet(g, idx, q, client=client, delai=1, modele="gpt-oss-32k"))
    assert res["reflexion"] and res["fin"]["cache"] is True
    assert res["reponse"] == "Réponse enregistrée [1]."
    journal = [json.loads(x) for x in config.JOURNAL.read_text(encoding="utf-8").splitlines()]
    assert journal[-1]["source"] == "cache" and journal[-1]["modele"] == "gpt-oss-32k"


def test_cle_du_cache_par_modele(donnees_temp):
    q = "Comment fonctionne l'algorithme des centres mobiles (k-means) ?"
    assert rag.cle_question(q, modele="gpt-oss-32k") != rag.cle_question(q, modele="gemma4-16k")
    assert rag.cle_question(q) == rag.cle_question(q.upper() + "  ", modele=config.MODELE_CHAT)
    # Ancien cache (clés sans modèle) : lu comme des réponses de Gemma ; repli sur l'autre modèle.
    config.CACHE.mkdir(parents=True)
    ancienne = rag.cle_question(q, modele="x").split("|", 1)[1]
    (config.CACHE / "reponses.json").write_text(json.dumps({ancienne: {"reponse": "g"}}), encoding="utf-8")
    assert rag.cle_question(q, modele="gemma4-16k") in rag.lire_cache()
    assert rag.chercher_cache(rag.cle_question(q, modele="gpt-oss-32k")) == ("gemma4-16k", {"reponse": "g"})


def test_silence_en_cours_de_reponse(g, idx, donnees_temp):
    q = "Qu'est-ce que l'ACP ?"
    lignes = [{"message": {"role": "assistant", "content": "Début de réponse"}, "done": False}, "pause",
              {"message": {"role": "assistant", "content": " trop tard"}, "done": False}]
    # Sans réponse enregistrée : « Réponse interrompue ».
    res = asyncio.run(rag.repondre_complet(g, idx, q, client=_ollama_simule(idx, lignes, pause=3), delai=1))
    assert res["erreur"].startswith("Réponse interrompue") and res["fin"]["cache"] is False
    assert rag.lire_cache() == {}
    # Avec une réponse enregistrée : elle est servie, marquée comme telle.
    asyncio.run(rag.enregistrer_cache(rag.cle_question(q), {
        "modele": config.MODELE_CHAT, "question": q, "document": None, "date": "2026-12-07T06:00:00+01:00",
        "reponse": "Réponse enregistrée [1].", "contexte": {"concepts": [], "citations": []}, "temps": {}}))
    sse = []

    async def lire():
        async for s in rag.repondre(g, idx, q, client=_ollama_simule(idx, lignes, pause=3), delai=1):
            sse.append(s)
    asyncio.run(lire())
    tout = "".join(sse)
    assert "Début de réponse" in tout and "trop tard" not in tout
    assert '"cache": true' in tout and "Réponse enregistrée [1]." in tout
    assert sse[-1].startswith("event: fin") and '"cache": true' in sse[-1]
    assert "event: erreur" not in tout


def test_consigne_sans_formule():
    assert "N'écris aucune formule" in rag.SYSTEME and "$" not in rag.SYSTEME


# ------------------------------------------------- recherche hybride (mots-clés + vecteurs)
def _passages(g, idx, q, hybride):
    v = ollama.embed([q], modele=config.MODELE_EMBED_QUESTIONS)[0]
    depart, sims = rag.concepts_depart(g, idx, v, q)
    concepts = rag.voisinage(g, depart, sims)
    return rag.choisir_passages(g, idx, v, concepts, depart, None, q, hybride=hybride)


def _avec_terme(idx, passages, terme):
    return [i for i in passages if normalise(terme) in normalise(idx.texte[i])]


def test_requete_mots_cles_sans_mots_vides():
    r = index.requete_mots_cles("Qu'est-ce que l'erreur out-of-bag d'une forêt aléatoire ? What is the OOB error?")
    assert r == '"erreur" OR "bag" OR "forêt" OR "aléatoire" OR "oob" OR "error"'
    assert index.requete_mots_cles("Qu'est-ce que c'est ?") is None


def test_fts_suit_les_passages(tmp_path):
    c = index.connexion(tmp_path)
    c.execute("INSERT INTO passages (doc_id, page, rang, texte) VALUES ('d', 1, 0, 'Indice de Gini et entropie')")
    c.commit()
    assert c.execute("SELECT rowid FROM passages_fts WHERE passages_fts MATCH 'gini'").fetchall() == [(1,)]
    assert c.execute("SELECT rowid FROM passages_fts WHERE passages_fts MATCH 'entropie'").fetchall()  # é → e
    c.execute("DELETE FROM passages WHERE doc_id = 'd'")
    c.commit()
    assert c.execute("SELECT rowid FROM passages_fts WHERE passages_fts MATCH 'gini'").fetchall() == []
    c.close()


def test_fusion_rrf():
    assert rag.fusion_rrf([[1, 2, 3], [3, 4]]) == [3, 1, 2, 4]


def test_hybride_gini(g, idx):
    q = "Comment l'indice de Gini sert-il à choisir les coupures dans un arbre de décision ?"
    ps = _passages(g, idx, q, True)
    assert len(ps) == rag.NB_PASSAGES and len(_avec_terme(idx, ps, "gini")) >= 2


def test_hybride_sigle_rare(g, idx):
    # « DDQN » (double deep Q-network) : 6 passages du corpus ; les vecteurs seuls n'en trouvent aucun.
    q = "Qu'est-ce qu'un DDQN ?"
    assert len(_avec_terme(idx, _passages(g, idx, q, True), "DDQN")) >= 2
    print("vecteurs seuls :", len(_avec_terme(idx, _passages(g, idx, q, False), "DDQN")))


def test_questions_de_demo_citations_valides(g, idx, donnees_temp):
    texte = (config.RACINE / "DEMO.md").read_text(encoding="utf-8")
    bloc = re.search(r"```demo\n(.*?)```", texte, re.S).group(1)
    lignes = [l.split(":", 1) for l in bloc.splitlines() if ":" in l]
    questions = [(v.strip(), None) for k, v in lignes if k == "question"]
    article = next(v.strip() for k, v in lignes if k == "article")
    questions += [(v.strip(), article) for k, v in lignes if k == "question-article"]
    assert len(questions) == 6 and config.RECHERCHE_HYBRIDE
    ollama.prechauffer("30m")
    for q, doc in questions:
        res = asyncio.run(rag.repondre_complet(g, idx, q, doc))
        _verifier_citations(g, res)
        assert res["fin"]["cache"] is False
        if doc:
            assert {c["document"] for c in res["contexte"]["citations"]} == {doc}
