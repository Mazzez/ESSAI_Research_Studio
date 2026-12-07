#!/usr/bin/env bash
# Test de la page dans Chrome sans interface (profil temporaire), par le protocole DevTools.
# Le serveur doit tourner sur 127.0.0.1:8100. Captures dans data/captures/.
set -euo pipefail
ICI=$(cd "$(dirname "$0")/.." && pwd)
PROFIL=$(mktemp -d)
mkdir -p "$ICI/data/captures"
google-chrome-stable --headless=new --disable-gpu --no-first-run --no-default-browser-check \
  --user-data-dir="$PROFIL" --remote-debugging-port=9333 about:blank >/dev/null 2>&1 &
CHROME=$!
trap 'kill $CHROME 2>/dev/null; wait $CHROME 2>/dev/null; sleep 1; rm -rf "$PROFIL" 2>/dev/null || true' EXIT
for _ in $(seq 1 20); do curl -sf 127.0.0.1:9333/json >/dev/null && break; sleep 0.5; done
node --no-warnings --experimental-websocket "$ICI/tests/page/test-page.mjs" 9333 "$ICI/data/captures" "${1:-}"   # $1 : « ?presentation=1 » pour le mode présentation
