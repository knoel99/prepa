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
  local DIR=$1 SUJET=$2 RAPPORT=$3 MATIERE=$4 ANNEE=$5
  local SUJET_PATH="data/sources/annales/$DIR/$SUJET"
  local RAPPORT_PATH="data/sources/annales/$DIR/$RAPPORT"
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

# ENS Maths C / Maths D — 2020 (programme 2013)
run_ens x-ens_mp_maths_2020 2020_MP_ENS_SUJET_MATHS_C.pdf 2020_MP_ENS_RAPPORT_MATHS_C.pdf "Maths C" 2020
run_ens x-ens_mp_maths_2020 2020_MP_ENS_SUJET_MATHS_D.pdf 2020_MP_ENS_RAPPORT_MATHS_D.pdf "Maths D" 2020

# ENS Maths C / Maths D — 2021 (programme 2013)
run_ens x-ens_mp_maths_2021 2021_MP_ENS_SUJET_MATHS_C.pdf 2021_MP_ENS_RAPPORT_MATHS_C.pdf "Maths C" 2021
run_ens x-ens_mp_maths_2021 2021_MP_ENS_SUJET_MATHS_D.pdf 2021_MP_ENS_RAPPORT_MATHS_D.pdf "Maths D" 2021

echo
echo "Terminé. Copies dans data/generated/copies/."
