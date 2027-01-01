#!/bin/sh
# Lancement en production du serveur SSR léger (`dist/server.mjs`).
# Versionné dans Git pour que les réglages V8 suivent les déploiements dès que
# la Start Command Render appelle `exec sh apps/web/start.sh` (aucun processus
# parent conservé grâce à `exec`).
set -eu
cd "$(dirname "$0")"
exec env \
  MALLOC_ARENA_MAX=2 \
  UV_THREADPOOL_SIZE=2 \
  KEEP_ALIVE_TIMEOUT=65000 \
  node \
    --max-old-space-size=80 \
    --max-semi-space-size=2 \
    --optimize-for-size \
    --no-turbofan \
    --no-concurrent-recompilation \
    dist/server.mjs -H 0.0.0.0 -p "${PORT:-3000}"
