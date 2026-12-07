#!/usr/bin/env python3
"""Répétition de la démo : pose les questions de DEMO.md au service, remplit le cache de
secours et mesure les temps. Vérifie aussi les parcours et l'article de DEMO.md.

Usage : .venv/bin/python scripts/demo.py [--vider] [--modele gpt-oss-32k] [--url http://127.0.0.1:8100]
  --vider  : vide d'abord data/cache/reponses.json et data/journal.jsonl, pour qu'ils ne
             contiennent ensuite que les questions de DEMO.md.
  --modele : modèle de réponse (défaut : config.MODELE_CHAT) ; le cache est rempli pour lui.
Code de sortie : nombre de vérifications en échec.
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from studio import config  # noqa: E402
from studio.rag import MODELE_ANCIEN_CACHE, citations_utilisees, cle_question, lire_cache  # noqa: E402


def lire_demo(chemin: Path) -> dict:
    bloc = re.search(r"```demo\n(.*?)```", chemin.read_text(encoding="utf-8"), re.S)
    if not bloc:
        raise SystemExit("bloc ```demo absent de DEMO.md")
    d = {"question": [], "parcours": [], "article": [], "question-article": []}
    for ligne in bloc.group(1).splitlines():
        if ":" in ligne and ligne.split(":", 1)[0].strip() in d:
            cle, val = ligne.split(":", 1)
            d[cle.strip()].append(val.strip())
    return d


def poser(client: httpx.Client, url: str, question: str, document: str | None, modele: str) -> dict:
    t0 = time.time()
    res = {"question": question, "document": document, "premier": None, "texte": "",
           "contexte": None, "fin": None, "erreur": None}
    with client.stream("POST", f"{url}/api/question", timeout=300,
                       json={"question": question, "document": document, "modele": modele}) as r:
        r.raise_for_status()
        ev = None
        for ligne in r.iter_lines():
            if ligne.startswith("event: "):
                ev = ligne[7:]
            elif ligne.startswith("data: "):
                data = json.loads(ligne[6:])
                if ev == "texte":
                    res["premier"] = res["premier"] or round(time.time() - t0, 2)
                    res["texte"] += data["morceau"]
                elif ev == "contexte":
                    res["contexte"] = data
                elif ev == "fin":
                    res["fin"] = data
                elif ev == "erreur":
                    res["erreur"] = data["message"]
    res["total"] = round(time.time() - t0, 2)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vider", action="store_true")
    ap.add_argument("--url", default=f"http://{config.HOTE}:{config.PORT}")
    ap.add_argument("--modele", default=config.MODELE_CHAT, choices=list(config.MODELES_CHAT))
    a = ap.parse_args()
    demo = lire_demo(config.RACINE / "DEMO.md")
    echecs = 0

    if a.vider:
        (config.CACHE / "reponses.json").unlink(missing_ok=True)
        config.JOURNAL.parent.mkdir(parents=True, exist_ok=True)
        config.JOURNAL.write_text("", encoding="utf-8")
        print("Cache et journal vidés.")

    with httpx.Client() as client:
        t0 = time.time()
        r = client.post(f"{a.url}/api/prechauffer", params={"modele": a.modele}, timeout=180)
        print(f"Préchauffage : {r.json()} ({time.time() - t0:.1f} s)")
        graphe = client.get(f"{a.url}/api/graph", timeout=30).json()
        pages = {n["id"]: n.get("pages") for n in graphe["nodes"]}

        a_poser = [(q, None) for q in demo["question"]]
        if demo["article"]:
            a_poser += [(q, demo["article"][0]) for q in demo["question-article"]]
        print(f"\nModèle : {a.modele}")
        print(f"{'':4}{'réflexion':>10}{'premier mot':>12}{'total':>8}{'contexte':>10}  sources citées / valides  question")
        for i, (q, doc) in enumerate(a_poser, 1):
            res = poser(client, a.url, q, doc, a.modele)
            cites = (res["contexte"] or {}).get("citations", [])
            utilises = citations_utilisees(res["texte"])
            valides = bool(utilises) and all(1 <= n <= len(cites) for n in utilises) and all(
                c["document"] in pages and 1 <= c["page"] <= (pages[c["document"]] or 10**6) for c in cites)
            if doc:
                valides = valides and {c["document"] for c in cites} == {doc}
            cache = bool(res["fin"] and res["fin"].get("cache"))
            ok = valides and not res["erreur"] and not cache
            echecs += not ok
            t = (res["fin"] or {}).get("temps", {})
            print(f"{'OK  ' if ok else 'ÉCHEC'}{t.get('reflexion') or '-':>8} s{res['premier'] or '-':>11} s{res['total']:>7} s{t.get('tokens_prompt') or '-':>10}"
                  f"  {len(utilises)}/{len(cites)} {'oui' if valides else 'NON'}"
                  f"{' (cache)' if cache else ''}  {q[:70]}{' [article]' if doc else ''}")
            if res["erreur"]:
                print("      erreur :", res["erreur"])

        print()
        for c in demo["parcours"]:
            p = client.get(f"{a.url}/api/parcours", params={"concept": c}, timeout=30)
            ok = p.status_code == 200 and p.json()["etapes"]
            echecs += not ok
            if ok:
                d = p.json()
                sans = sum(1 for e in d["etapes"] if not e["page"])
                print(f"{'OK  ' if ok else 'ÉCHEC'} parcours {d['cible']['libelle']} : {len(d['etapes'])} notions, "
                      f"années {[g['annee'] for g in d['groupes']]}, {sans} sans page")
            else:
                print(f"ÉCHEC parcours {c} : {p.status_code}")
        for art in demo["article"]:
            r = client.get(f"{a.url}/api/article/{art}", timeout=30)
            ok = r.status_code == 200 and r.json()["concepts_cours"]
            echecs += not ok
            if ok:
                d = r.json()
                print(f"OK   article {d['titre']} : concepts du cours {[c['libelle'] for c in d['concepts_cours']]}, "
                      f"{len(d['notions_nouvelles'])} notions hors cours, parcours de {len(d['etapes'])} notions")
            else:
                print(f"ÉCHEC article {art} : {r.status_code}")

    # Le cache et le journal ne doivent contenir que les questions de DEMO.md.
    attendues = {cle_question(q, d, a.modele) for q, d in a_poser}
    cache = lire_cache()
    journal = [json.loads(l) for l in config.JOURNAL.read_text(encoding="utf-8").splitlines() if l.strip()] \
        if config.JOURNAL.exists() else []
    manquantes = attendues - set(cache)
    en_trop = set(cache) - attendues
    hors_demo = [j["question"] for j in journal
                 if cle_question(j["question"], j.get("document"), j.get("modele", MODELE_ANCIEN_CACHE)) not in attendues]
    ok = not manquantes and (not a.vider or (not en_trop and not hors_demo))
    echecs += not ok
    print(f"\n{'OK  ' if ok else 'ÉCHEC'} cache : {len(cache)} réponses ({len(manquantes)} manquantes, "
          f"{len(en_trop)} hors DEMO.md) ; journal : {len(journal)} entrées ({len(hors_demo)} hors DEMO.md)")
    print("\nTout est prêt." if not echecs else f"\n{echecs} vérification(s) en échec.")
    return echecs


if __name__ == "__main__":
    sys.exit(main())
