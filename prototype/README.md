# ESSAI Research Studio (prototype sur la tour)

## En bref

ESSAI Research Studio est un prototype qui aide les étudiants de l'ESSAI à réviser à partir de leurs
propres cours. Il s'appuie sur un graphe des notions des cinq matières (analyse des données, data mining,
machine learning et deep learning, IA et traitement du langage, grands modèles de langage) et tourne
entièrement sur une machine locale, sans service en ligne. Il offre quatre fonctions :

- **Explorer** : parcourir le graphe des notions et ouvrir la fiche de chacune ;
- **Question** : poser une question et obtenir une réponse qui cite la page exacte du cours à relire ;
- **Parcours** : voir quelles notions revoir, de la 1re à la 3e année, avant d'aborder une notion ;
- **Article** : préparer la lecture d'un article à partir des notions du cours qu'il utilise.

Chiffres du 7 décembre 2026 : 265 notions et 131 documents. Une première mesure de justesse sur 12 questions :
20 des 30 phrases citées sont entièrement appuyées par la page citée (8 en partie, 2 non) ; les 2 questions
hors du corpus sont bien refusées ; le premier mot de la réponse arrive en 7 s environ, la réponse complète
en 15 s environ.

Limites : cette mesure est petite, les questions ont été écrites par l'équipe et la vérification est faite
par un second modèle, qui peut se tromper. Le modèle ne cite pas toujours une page après chaque phrase et
peut se tromper sur des points précis : il faut relire la page indiquée. Les diapositives dont le texte est
dans des images et les documents scannés ne sont pas lus. Il faut une carte graphique d'environ 12 Go.

Outil pour les étudiants de l'ESSAI, construit sur le graphe de connaissances des cinq matières
(Analyse des données, Data Mining, ML/DL, IA (NLP), LLM) :

- **Explorer** le graphe : filtres par matière, année et type, ponts entre matières, fiche d'un concept ;
- **Question** : réponse en français de `gpt-oss-32k` (ou `gemma4-16k`, au choix dans l'onglet) à partir
  des cours, articles et livres, avec des
  renvois [n] qui ouvrent le PDF à la bonne page ; les concepts utilisés s'allument dans le graphe ;
- **Parcours** : notions à revoir avant un concept, de la 1re à la 3e année, avec la page où les revoir ;
- **Article** : concepts du cours qu'un article mobilise, parcours pour le lire, notions hors cours,
  et questions limitées à cet article.

Accès réservé au tailnet : **https://tour.<tailnet>.ts.net:8443**. Rien n'est ouvert sur Internet ni
sur le réseau local. Déroulé de la démonstration : `DEMO.md`.

## Organisation

```
~/studio/                      dépôt git (auteur : Mazzez Mohamed Amine)
  studio/                      paquet Python
    config.py                  chemins, modèles, exclusions, libellés de remplacement
    graphe.py                  chargement du graphe (contrat 1.0), matières, années, ponts
    parcours.py                parcours de révision, préparation d'un article
    textes.py                  extraction page par page (PyMuPDF, python-pptx), accents, plans Beamer
    index.py                   passages, vecteurs bge-m3, SQLite + numpy, index plein texte FTS5,
                               réindexation incrémentale
    rag.py                     questions avec citations (GraphRAG), cache de secours, journal
    ollama.py                  appels à l'API native d'Ollama
    api.py                     API FastAPI et page
  static/                      index.html, app.js, style.css, vendor/ (aucun CDN, voir vendor/VERSIONS.md)
  scripts/                     indexer.py, controle_pages.py, verif-studio.sh, test-page.sh, demo.py
  systemd/studio.service       copie du service utilisateur installé
  tests/                       pytest (+ tests/page : test de la page dans Chrome sans interface)
  rapports/                    contrôle des pages citées en preuve
  data/                        hors git
    kit/                       kit de Codex (squelette, outils)
    corpus-AAAAMMJJ-HHMM/      une version du corpus avec son graph/ et kit-graphe-codex/
    corpus -> corpus-…         version active (retour arrière : changer le lien)
    index/                     textes extraits, index.sqlite, vecteurs/, concepts.npy, pdf/ (PPTX convertis)
    cache/reponses.json        réponses enregistrées (secours si Ollama ne répond pas en 45 s)
    journal.jsonl              questions et réponses de la séance
    controle-pages.{md,json}   dernier contrôle des pages
```

## Ports et accès

| Port | Quoi | Écoute | Accessible depuis |
|---|---|---|---|
| 8100/tcp | uvicorn (`studio.service`) | 127.0.0.1 | la tour seulement |
| 8443/tcp | `tailscale serve` → 127.0.0.1:8100, HTTPS (certificat Let's Encrypt de `tour.<tailnet>.ts.net`) | adresse Tailscale | le tailnet seulement |
| 443/tcp | `tailscale serve` → Open WebUI (inchangé) | adresse Tailscale | le tailnet |

Aucune règle firewalld n'a été ajoutée. Le studio n'a pas d'authentification : seul le tailnet y accède.

## Installation (déjà faite le 2026-12-06)

```bash
cd ~/studio && uv sync                                    # .venv, Python 3.13 (pyproject.toml, uv.lock)
.venv/bin/python scripts/indexer.py                       # ~8 min pour le corpus, bge-m3 sur le GPU
cp systemd/studio.service ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now studio
# bloc sudo : ~/serveur/blocs-sudo/2026-12-06-studio-tailscale-serve.sh
#   (tailscale serve --bg --https=8443 http://127.0.0.1:8100)
```

Dépendances système utilisées : `uv`, Ollama (`gpt-oss-32k`, `gemma4-16k`, `bge-m3`, `bge-m3-cpu`), LibreOffice (`soffice`, pour
convertir les PPTX en PDF à l'indexation), Chrome (seulement pour `scripts/test-page.sh`).

## Commandes

```bash
~/studio/scripts/verif-studio.sh [--question]   # bilan sans sudo ; code de sortie = nombre d'échecs
systemctl --user status studio                  # état du service
systemctl --user restart studio                 # après une réindexation ou un changement de code
journalctl --user -u studio -n 50               # journal du service
cd ~/studio && .venv/bin/python -m pytest -q    # tests (Ollama et l'index requis pour test_rag)
scripts/test-page.sh                            # la page dans Chrome sans interface (service lancé)
.venv/bin/python scripts/controle_pages.py      # pages citées en preuve dans le graphe
.venv/bin/python scripts/demo.py                # pose les questions de DEMO.md, remplit le cache
# pytest et test-page.sh écrivent aussi dans le cache et le journal : avant une démo, finir par
# .venv/bin/python scripts/demo.py --vider (cache et journal = questions de DEMO.md seulement)
curl -s -X POST 127.0.0.1:8100/api/prechauffer  # charge gpt-oss-32k pour 60 min (la page le fait à l'ouverture)
```

Modèles (`studio/config.py`) :
- réponses : `gpt-oss-32k` par défaut (11 Go, 11 %/89 % CPU/GPU, réflexion `medium`, température 0,2) ;
  `gemma4-16k` au choix dans l'onglet Question (7,7 Go, 100 % GPU, sans réflexion). Revenir à Gemma par
  défaut : `MODELE_CHAT = "gemma4-16k"`, puis redémarrer le service. Changer de modèle prend 16 s
  (vers Gemma) à 25-40 s (vers gpt-oss) : la page le charge dès qu'on change le sélecteur ;
- vecteurs : `bge-m3` (GPU) pour l'indexation, `bge-m3-cpu` pour les questions, pour qu'Ollama ne
  décharge pas le modèle de réponse à chaque question (mêmes vecteurs, cosinus > 0,99999).
L'appli n'envoie jamais de `num_ctx`. Le texte de la réflexion n'est ni affiché (la page montre
« Réflexion en cours… » et les secondes) ni enregistré. Le cache de secours est indexé par
(modèle, question) ; il est servi si Ollama ne renvoie rien pendant 45 s avant le premier mot.

## Mettre à jour le graphe ou le corpus

1. Décompresser la nouvelle version dans `data/corpus-AAAAMMJJ-HHMM/` (le dossier qui contient `graph/`
   est la racine du corpus).
2. Valider : `cd data/corpus-AAAAMMJJ-HHMM && python3 -I kit-graphe-codex/tools/valider_graphe.py graph --corpus .`
   (0 erreur attendue).
3. Basculer : `ln -sfn corpus-AAAAMMJJ-HHMM ~/studio/data/corpus`.
4. Réindexer : `.venv/bin/python scripts/indexer.py` (seuls les fichiers dont le sha256 a changé sont
   retraités ; les documents disparus sont retirés de l'index).
5. `systemctl --user restart studio`, puis `pytest -q`, `scripts/controle_pages.py` et `scripts/verif-studio.sh`.

Retour arrière : remettre le lien vers l'ancienne version, réindexer, redémarrer.

Graphe en service depuis le 2026-12-07 (8 h 06) : `corpus-20261207-0806`, passe v3 de Codex (arrêtée pendant
T3, alias « KNN » et « indice de Gini » rétablis, étape « 7-final »). Pour revenir au graphe d'avant :

```bash
cd ~/studio/data && ln -sfn corpus-20261206-2256 corpus
cp -a index/concepts-7final-avant-v3.npy index/concepts.npy && cp -a index/concepts-7final-avant-v3.json index/concepts.json
systemctl --user restart studio && cd ~/studio && .venv/bin/python scripts/demo.py --vider
```

(les documents et l'index de passages sont les mêmes pour les deux graphes ; DEMO.md : P2 avait 3 notions).

Réglages dans `studio/config.py` :
- `DOCUMENTS_EXCLUS` / `MOTIFS_EXCLUSION` : documents ni indexés ni affichés (vides depuis le 2026-12-06 au
  soir, les livres sont traités comme les autres documents) ;
- `RECHERCHE_HYBRIDE` : après les pages citées par le graphe, fusion par rang réciproque (k = 60) de
  30 passages par mots-clés (BM25, table FTS5 `passages_fts`, sans mots vides) et de 30 par vecteurs ;
  `False` pour revenir aux vecteurs seuls. La table FTS5 suit les passages (déclencheurs SQLite) et se
  remplit seule depuis eux si elle manque ;
- `LIBELLES_REMPLACEMENT` : titres lisibles pour l'affichage et le tri, quand le libellé du graphe n'est
  qu'un nom de fichier (le graphe n'est pas modifié).

## Sécurité

- La page n'affiche que des libellés : aucun chemin ni nom de fichier n'est envoyé par l'API ;
  `/docs/{id}` ne sert que les fichiers connus du graphe (aucun chemin libre).
- Le texte extrait des PDF est une donnée : il n'est jamais exécuté. La page l'insère en texte brut ; la
  réponse du modèle passe par marked puis DOMPurify (images, formulaires et cadres interdits), avec une
  politique CSP stricte (`script-src 'self'`).
- Le service tourne sous `mazzez`, sans sudo, avec `NoNewPrivileges`.

## Comment tout annuler

Du plus récent au plus ancien :

1. **Accès Tailscale** : `sudo tailscale serve --https=8443 off` (la règle 443 d'Open WebUI ne bouge pas).
2. **Service** :
   ```bash
   systemctl --user disable --now studio
   rm ~/.config/systemd/user/studio.service && systemctl --user daemon-reload
   ```
3. **Modèle bge-m3 chargé** : il se décharge seul après 30 min (`ollama stop bge-m3` pour le faire tout de suite).
   Aucun modèle n'a été téléchargé ni modifié.
4. **Dépôt et données** : `rm -rf ~/studio` (environ 1 Go avec `data/` : corpus, index, cache). Les originaux
   du corpus (Bureau, `~/graph-v2.zip`, `~/Téléchargements/kit-graphe-codex.zip`) n'ont pas été modifiés.
5. **Documentation du serveur** : retirer la section « Studio » de `~/serveur/README.md` et de
   `~/serveur/CLAUDE.md`, et le bloc `~/serveur/blocs-sudo/2026-12-06-studio-tailscale-serve.sh`.
