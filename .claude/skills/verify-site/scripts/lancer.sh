#!/usr/bin/env bash
# Lance une instance isolée du site (API Django + front Next.js) pour vérification.
# Base SQLite et ports propres : ne touche ni db.sqlite3 ni un `make dev` en cours.
# Usage : .claude/skills/verify-site/scripts/lancer.sh   (depuis la racine du dépôt)
set -euo pipefail
RACINE="$(git rev-parse --show-toplevel)"
ETAT="$RACINE/data/generated/verification/.instance"
API_PORT="${VERIFY_API_PORT:-8100}"
WEB_PORT="${VERIFY_WEB_PORT:-3100}"
PY="$RACINE/.venv/bin/python"

if [ -f "$ETAT/api.pid" ] && kill -0 "$(cat "$ETAT/api.pid")" 2>/dev/null; then
  echo "Instance déjà lancée (voir $ETAT). Lancer nettoyer.sh d'abord." >&2
  exit 1
fi
for port in "$API_PORT" "$WEB_PORT"; do
  if (exec 3<>"/dev/tcp/127.0.0.1/$port") 2>/dev/null; then
    echo "Port $port déjà pris par un autre processus : on ne le pilote pas." >&2
    exit 1
  fi
done
[ -x "$PY" ] || { echo "Pas de .venv : make venv && pip install -e '.[dev,web]'" >&2; exit 1; }
[ -d "$RACINE/apps/web/node_modules" ] || { echo "Pas de node_modules : make web-install" >&2; exit 1; }

rm -rf "$ETAT" && mkdir -p "$ETAT"
SECRET="verify-$(head -c 12 /dev/urandom | od -An -tx1 | tr -d ' \n')"
cat > "$ETAT/env" <<ENV
export DJANGO_DEBUG=true
export DJANGO_SECRET_KEY=verification-locale-uniquement
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
export DOCUMENT_STORAGE=local
export DATABASE_URL=sqlite:///$ETAT/base.sqlite3
export BELLECOPIE_FRONT_SECRET=$SECRET
export API_ORIGIN=http://127.0.0.1:$API_PORT
# Cache des données du front ramené à 60 s (5 min en production) : les parcours
# attendent une fiche ou une révision semée pendant le passage.
export BELLECOPIE_CACHE_DONNEES_S=60
export VERIFY_API=http://127.0.0.1:$API_PORT
export VERIFY_WEB=http://localhost:$WEB_PORT
ENV
# Lien de don facultatif (VERIFY_LIEN_DON) : le parcours vérifie alors « Soutenir » et /soutenir.
if [ -n "${VERIFY_LIEN_DON:-}" ]; then
  echo "export BELLECOPIE_LIEN_DON=$VERIFY_LIEN_DON" >>"$ETAT/env"
fi
# shellcheck disable=SC1091
. "$ETAT/env"

cd "$RACINE/apps/api"
"$PY" manage.py migrate --noinput >"$ETAT/migrate.log" 2>&1
"$PY" manage.py ingest_annales >"$ETAT/annales.log" 2>&1
"$PY" manage.py seed_demo >"$ETAT/demo.log" 2>&1
setsid "$PY" manage.py runserver "127.0.0.1:$API_PORT" --noreload >"$ETAT/api.log" 2>&1 &
echo $! >"$ETAT/api.pid"

cd "$RACINE/apps/web"
setsid npx next dev -p "$WEB_PORT" >"$ETAT/web.log" 2>&1 &
echo $! >"$ETAT/web.pid"

# Prêt = utilisable : la fiche de démo est servie par le front, pas seulement un port ouvert.
for _ in $(seq 1 120); do
  if curl -fsS -o /dev/null "$VERIFY_WEB/epreuves/demo_mp_maths-a_2024" 2>/dev/null; then
    echo "Prêt : $VERIFY_WEB (API $VERIFY_API). État : $ETAT"
    exit 0
  fi
  sleep 1
done
echo "Le front ne sert pas la fiche de démo après 120 s. Journaux : $ETAT/{api,web}.log" >&2
exit 1
