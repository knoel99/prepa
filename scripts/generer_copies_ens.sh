#!/usr/bin/env bash
# Génère les copies IA (corrigés, rapport du jury injecté) des épreuves ENS (Maths C/D).
# Prérequis : `bellecopie` installé (pip install -e .) et ANTHROPIC_API_KEY dans .env.
# Usage : bash scripts/generer_copies_ens.sh [--provider opus] [--effort high]
set -euo pipefail

PROVIDER="${PROVIDER:-opus}"
EFFORT="${EFFORT:-high}"

# Lecture des arguments nommés optionnels.
while [[ $# -gt 0 ]]; do
  case "$1" in
    --provider) PROVIDER="$2"; shift 2 ;;
    --effort)   EFFORT="$2";   shift 2 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

PROG_MPSI=data/sources/programmes/programme_mpsi_maths.md
PROG_MP=data/sources/programmes/programme_mp_maths.md

for f in "$PROG_MPSI" "$PROG_MP"; do
  [[ -f "$f" ]] || { echo "Programme manquant : $f" >&2; exit 1; }
done

run_ens() {
  local ANNEE=$1 LETTRE=$2
  local MATIERE="Maths $LETTRE"
  local DOSSIER="data/sources/annales/ens_mp_maths-${LETTRE,,}_$ANNEE"
  local SUJET_PATH="$DOSSIER/sujet.pdf"
  local RAPPORT_PATH="$DOSSIER/rapport.pdf"
  # Certains postes possèdent déjà ces documents sous les noms de l'ancien manifeste.
  local ANCIEN="data/sources/annales/x-ens_mp_maths_$ANNEE/${ANNEE}_MP_ENS"
  [[ -f "$SUJET_PATH" ]] || SUJET_PATH="${ANCIEN}_SUJET_MATHS_$LETTRE.pdf"
  [[ -f "$RAPPORT_PATH" ]] || RAPPORT_PATH="${ANCIEN}_RAPPORT_MATHS_$LETTRE.pdf"
  if [[ ! -f "$SUJET_PATH" ]]; then
    echo "[skip] Sujet manquant : $SUJET_PATH"
    return
  fi
  if [[ ! -f "$RAPPORT_PATH" ]]; then
    echo "[skip] Rapport manquant : $RAPPORT_PATH"
    return
  fi
  echo
  echo "=== ENS $MATIERE $ANNEE ==="
  bellecopie copie \
    --sujet     "$SUJET_PATH" \
    --rapport   "$RAPPORT_PATH" \
    --programme "$PROG_MPSI" \
    --programme "$PROG_MP" \
    --concours  ENS --filiere MP --matiere "$MATIERE" --annee "$ANNEE" \
    --provider  "$PROVIDER" --effort "$EFFORT"
}

# Programme 2013 pour les deux sessions.
for annee in 2020 2021; do
  run_ens "$annee" C
  run_ens "$annee" D
done

echo
echo "Terminé. Copies dans data/generated/copies/."
