#!/usr/bin/env bash
# Arrête ce que lancer.sh a démarré (par PID de groupe, jamais par nom) et efface
# l'état de l'instance. Les preuves (data/generated/verification/<horodatage>/) restent.
set -uo pipefail
RACINE="$(git rev-parse --show-toplevel)"
ETAT="$RACINE/data/generated/verification/.instance"
for nom in web api; do
  pid=$(cat "$ETAT/$nom.pid" 2>/dev/null) || continue
  kill -TERM -- "-$pid" 2>/dev/null || kill -TERM "$pid" 2>/dev/null || true
done
sleep 1
for nom in web api; do
  pid=$(cat "$ETAT/$nom.pid" 2>/dev/null) || continue
  kill -KILL -- "-$pid" 2>/dev/null || true
done
rm -rf "$ETAT"
echo "Instance arrêtée. Preuves conservées sous $RACINE/data/generated/verification/"
