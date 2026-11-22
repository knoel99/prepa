#!/usr/bin/env bash
# Lecture seule : cette instance vaut-elle d'être pilotée ? Code de sortie ≠ 0 sinon.
set -uo pipefail
RACINE="$(git rev-parse --show-toplevel)"
ETAT="$RACINE/data/generated/verification/.instance"
[ -f "$ETAT/env" ] || { echo "KO : aucune instance (lancer.sh)"; exit 1; }
# shellcheck disable=SC1091
. "$ETAT/env"
ok=0
for nom in api web; do
  if kill -0 "$(cat "$ETAT/$nom.pid" 2>/dev/null)" 2>/dev/null; then echo "ok : processus $nom vivant"
  else echo "KO : processus $nom mort (voir $ETAT/$nom.log)"; ok=1; fi
done
code=$(curl -s -o /dev/null -w '%{http_code}' "$VERIFY_API/healthz")
[ "$code" = 200 ] && echo "ok : /healthz 200" || { echo "KO : /healthz $code"; ok=1; }
# Le catalogue refuse sans secret et répond avec le secret de CETTE instance.
code=$(curl -s -o /dev/null -w '%{http_code}' "$VERIFY_API/api/catalog/instantane/")
[ "$code" = 403 ] && echo "ok : catalogue 403 sans secret" || { echo "KO : catalogue $code sans secret"; ok=1; }
code=$(curl -s -o /dev/null -w '%{http_code}' -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" "$VERIFY_API/api/catalog/instantane/")
[ "$code" = 200 ] && echo "ok : catalogue 200 avec le secret de l'instance" || { echo "KO : catalogue $code avec secret (autre instance sur le port ?)"; ok=1; }
code=$(curl -s -o /dev/null -w '%{http_code}' "$VERIFY_WEB/epreuves/demo_mp_maths-a_2024")
[ "$code" = 200 ] && echo "ok : fiche de démo 200" || { echo "KO : fiche de démo $code"; ok=1; }
exit $ok
