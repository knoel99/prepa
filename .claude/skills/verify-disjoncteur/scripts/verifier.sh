#!/usr/bin/env bash
# Vérifie le modèle TLA+ du disjoncteur (apps/web/src/lib/disjoncteur.ts) avec TLC.
#   1. le modèle du code doit passer ;
#   2. chaque mutant (défaut injecté) doit échouer, sinon le contrôle ne prouve rien ;
#   3. le code couvert ne doit pas avoir changé depuis le commit de synchronisation.
# Usage : verifier.sh            (tout)
#         verifier.sh <mutant>   (un seul cas, trace complète : aucun | sans_drapeau | sans_finally)
set -euo pipefail

ICI="$(cd "$(dirname "$0")/.." && pwd)"
RACINE="$(git -C "$ICI" rev-parse --show-toplevel)"
VERSION=1.7.4
SHA=936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88
JAR="${XDG_CACHE_HOME:-$HOME/.cache}/bellecopie/tla2tools-$VERSION.jar"
COUVERTS=(apps/web/src/lib/disjoncteur.ts)

command -v java >/dev/null || { echo "java introuvable (TLC demande Java 11 ou plus)" >&2; exit 2; }
if ! echo "$SHA  $JAR" | sha256sum -c --status 2>/dev/null; then
  mkdir -p "$(dirname "$JAR")"
  curl -fsSLo "$JAR.part" "https://github.com/tlaplus/tlaplus/releases/download/v$VERSION/tla2tools.jar"
  echo "$SHA  $JAR.part" | sha256sum -c --status || { echo "empreinte de tla2tools.jar inattendue" >&2; exit 2; }
  mv "$JAR.part" "$JAR"
fi

TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

tlc() { # $1 = mutant ; écrit la sortie de TLC dans $TMP/$1.log, rend le code de TLC
  sed "s/Mutant = \"aucun\"/Mutant = \"$1\"/" "$ICI/modele/Disjoncteur.cfg" > "$TMP/$1.cfg"
  (cd "$ICI/modele" && java -XX:+UseParallelGC -jar "$JAR" -workers auto -metadir "$TMP/meta-$1" \
     -config "$TMP/$1.cfg" Disjoncteur.tla) 2>&1 | grep -v '^Picked up JAVA_TOOL_OPTIONS' > "$TMP/$1.log"
  return "${PIPESTATUS[0]}"
}

if [ $# -eq 1 ]; then tlc "$1" || true; cat "$TMP/$1.log"; exit 0; fi

statut=0
if tlc aucun; then echo "OK      modèle du code : UnSeulEssai et Retablissement tiennent"
else echo "ÉCHEC   modèle du code :"; cat "$TMP/aucun.log"; statut=1; fi

for m in sans_drapeau sans_finally; do
  if tlc "$m"; then echo "ÉCHEC   mutant $m non détecté : le modèle ne prouve plus rien"; statut=1
  else echo "OK      mutant $m détecté ($(grep -m1 -E 'violated' "$TMP/$m.log" | sed 's/^Error: //'))"; fi
done

SYNC="$(sed -n 's/^Commit de synchronisation : `\([0-9a-f]\{40\}\)`.*/\1/p' "$ICI/SKILL.md")"
if ! git -C "$RACINE" cat-file -e "$SYNC^{commit}" 2>/dev/null; then
  echo "À REVOIR commit de synchronisation $SYNC introuvable (historique incomplet ? git fetch --unshallow)"; statut=3
elif ! git -C "$RACINE" diff --quiet "$SYNC" -- "${COUVERTS[@]}"; then
  echo "À REVOIR le code couvert a changé depuis $SYNC :"
  git -C "$RACINE" diff --stat "$SYNC" -- "${COUVERTS[@]}"
  [ $statut -eq 0 ] && statut=3
else echo "OK      code couvert inchangé depuis la synchronisation"; fi
exit $statut
