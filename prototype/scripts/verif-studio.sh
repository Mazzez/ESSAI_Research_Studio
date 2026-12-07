#!/usr/bin/env bash
# Vérification d'ESSAI Research Studio, sans sudo (avant une démo, après un redémarrage ou une
# mise à jour du graphe). N'utilise que des requêtes GET et HEAD ; ne charge aucun modèle.
# Usage : ~/studio/scripts/verif-studio.sh [--question]
#   --question : pose aussi une question de test (charge le modèle par défaut s'il ne l'est pas, 25 à 40 s).
# Code de sortie : nombre de vérifications en échec (0 = tout va bien).
set -uo pipefail
ICI=$(cd "$(dirname "$0")/.." && pwd)
URL_LOCAL=http://127.0.0.1:8100
URL_TS="https://tour.<tailnet>.ts.net:8443"   # adresse Tailscale du serveur (à adapter)
echecs=0
ok()    { printf '  OK      %s\n' "$*"; }
echec() { printf '  ÉCHEC   %s\n' "$*"; echecs=$((echecs + 1)); }
note()  { printf '  NOTE    %s\n' "$*"; }
verifie() { local nom=$1; shift; if "$@" >/dev/null 2>&1; then ok "$nom"; else echec "$nom"; fi; }
json() { "$ICI/.venv/bin/python" -I -c "import json,sys; d=json.load(sys.stdin); print($1)"; }

echo "== Service studio.service (utilisateur)"
verifie "actif"   systemctl --user is-active --quiet studio
verifie "activé au démarrage" systemctl --user is-enabled --quiet studio
note "redémarrages automatiques depuis son lancement : $(systemctl --user show -p NRestarts --value studio)"
ecoute=$(ss -ltnH 'sport = :8100' | awk '{print $4}' | sort -u | tr '\n' ' ')
if [[ "$ecoute" == "127.0.0.1:8100 " ]]; then ok "écoute sur 127.0.0.1:8100 seulement"
else echec "écoute inattendue sur le port 8100 : ${ecoute:-aucune}"; fi

echo "== Données"
lien=$(readlink "$ICI/data/corpus" 2>/dev/null)
if [[ -n "$lien" && -f "$ICI/data/corpus/graph/nodes.jsonl" ]]; then ok "corpus actif : data/corpus -> $lien"
else echec "lien data/corpus absent ou cassé"; fi
libre=$(df -h --output=avail "$ICI/data" | tail -1 | tr -d ' ')
note "espace libre sur le disque : $libre"

echo "== API en local (GET)"
if s=$(curl -sf -m 10 "$URL_LOCAL/api/sante"); then
  ok "/api/sante : $(echo "$s" | json '"graphe « %s », %d nœuds ; index %d documents, %d passages" % (d["graphe"]["etape"], d["graphe"]["noeuds"], d["index"]["documents"], d["index"]["passages"])')"
  [[ $(echo "$s" | json 'd["index"]["passages"]') -gt 0 ]] && ok "index chargé" || echec "index vide : lancer scripts/indexer.py puis redémarrer le service"
  [[ $(echo "$s" | json 'd["ollama"]["joignable"]') == True ]] && ok "Ollama joignable" || echec "Ollama injoignable"
  note "modèles chargés : $(echo "$s" | json '", ".join(m["nom"] for m in d["ollama"]["modeles_charges"]) or "aucun"')"
  note "réponses enregistrées (cache de secours) : $(echo "$s" | json 'd["cache"]["reponses"]')"
else echec "/api/sante ne répond pas en local"; fi
verifie "page / (HEAD)" curl -sfI -m 10 "$URL_LOCAL/"
verifie "un document s'ouvre (/docs, PDF)" bash -c "curl -sf -m 10 -r 0-4 \"$URL_LOCAL/docs/document:course.analyse-donnees.2-acp\" | grep -q '%PDF-'"

echo "== Accès par Tailscale (HTTPS)"
verifie "studio  $URL_TS/api/sante" curl -sf -m 15 "$URL_TS/api/sante"
verifie "studio  $URL_TS/ (HEAD)" curl -sfI -m 15 "$URL_TS/"
verifie "Open WebUI toujours sur 443" curl -sf -m 15 "https://tour.<tailnet>.ts.net/health"
serve=$(tailscale serve status 2>&1)
if echo "$serve" | grep -q ':8443' && echo "$serve" | grep -q '127.0.0.1:8100'; then ok "tailscale serve : règle 8443 -> 127.0.0.1:8100"
else echec "tailscale serve : règle 8443 absente"; fi

echo "== Port 8100 fermé hors de la tour"
for ip in $(ip -4 -o addr show scope global | awk '{print $4}' | cut -d/ -f1); do
  if curl -s -m 5 -o /dev/null "http://$ip:8100/"; then echec "8100 répond sur $ip"
  else ok "8100 refusé sur $ip"; fi
done

echo "== Mémoire GPU"
autres=$(ollama ps 2>/dev/null | awk 'NR>1 && $1 !~ /^(gpt-oss-32k|gemma4-16k|bge-m3|bge-m3-cpu):/ {print $1}' | tr '\n' ' ')
if [[ -z "$autres" ]]; then ok "seuls gpt-oss-32k, gemma4-16k, bge-m3(-cpu) peuvent être chargés : rien d'autre"
else echec "autres modèles chargés : $autres (ollama stop <nom>)"; fi
note "nvidia-smi : $(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader 2>&1)"

echo "== Veille"
if [[ -e "$HOME/.reste-eveillee" ]]; then note "~/.reste-eveillee présent : l'auto-veille est bloquée"
else note "~/.reste-eveillee absent : la tour peut s'endormir après 30 min d'inactivité"; fi

if [[ "${1:-}" == "--question" ]]; then
  echo "== Question de test (flux SSE)"
  sortie=$(curl -sN -m 120 "$URL_LOCAL/api/question" -H 'Content-Type: application/json' \
    -d '{"question":"Qu'"'"'est-ce qu'"'"'un tableau de contingence ?"}')
  if echo "$sortie" | grep -q '^event: fin'; then
    ok "réponse complète : $(echo "$sortie" | grep -A1 '^event: fin' | tail -1 | cut -c7- | json '"premier mot %s s, total %s s" % (d["temps"]["premier_mot"], d["temps"]["total"])')"
  else echec "pas de réponse complète : $(echo "$sortie" | head -c 200)"; fi
fi

echo
if [[ $echecs -eq 0 ]]; then echo "Tout est en ordre."; else echo "$echecs vérification(s) en échec."; fi
exit "$echecs"
