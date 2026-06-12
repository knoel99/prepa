#!/usr/bin/env bash
# Génère les corrigés des épreuves X (Maths A/B) présentes dans rapports-jury/.
# Prérequis : `prepa` installé (pip install -e .) et ANTHROPIC_API_KEY dans .env.
# Usage : bash scripts/generer_corriges_x.sh [--provider opus] [--effort high]
#
# État du corpus au 2026-06-12 :
#   2022 Maths A ✅ sujet + rapport  → prêt
#   2022 Maths B ✅ sujet + rapport  → prêt
#   2023 Maths B 📄 rapport seul     → sujet manquant (à collecter sur SCEI)
#   2024 Maths B 📄 rapport seul     → sujet manquant
#   autres années ❌                  → à collecter (voir INVENTAIRE.md)
set -euo pipefail

PROVIDER="${PROVIDER:-opus}"
EFFORT="${EFFORT:-high}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --provider) PROVIDER="$2"; shift 2 ;;
    --effort)   EFFORT="$2";   shift 2 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

PROG_MPSI=programmes/programme_mpsi_maths.md
PROG_MP=programmes/programme_mp_maths.md

for f in "$PROG_MPSI" "$PROG_MP"; do
  [[ -f "$f" ]] || { echo "Programme manquant : $f" >&2; exit 1; }
done

run_x() {
  local DIR=$1 SUJET=$2 RAPPORT=$3 MATIERE=$4 ANNEE=$5
  local SUJET_PATH="rapports-jury/$DIR/$SUJET"
  local RAPPORT_PATH="rapports-jury/$DIR/$RAPPORT"
  if [[ ! -f "$SUJET_PATH" ]]; then
    echo "[skip] Sujet manquant : $SUJET_PATH"
    return
  fi
  if [[ ! -f "$RAPPORT_PATH" ]]; then
    echo "[skip] Rapport manquant : $RAPPORT_PATH"
    return
  fi
  echo
  echo "=== X $MATIERE $ANNEE ==="
  prepa corriger \
    --sujet     "$SUJET_PATH" \
    --rapport   "$RAPPORT_PATH" \
    --programme "$PROG_MPSI" \
    --programme "$PROG_MP" \
    --concours  "X-ENS" --filiere MP --matiere "$MATIERE" --annee "$ANNEE" \
    --provider  "$PROVIDER" --effort "$EFFORT"
}

# X Maths A / Maths B — 2022 (programme 2013)
run_x x-ens_mp_maths_2022 2022_MP_SUJET_MATHS_A_X.pdf 2022_MP_RAPPORT_MATHS_A_X.pdf "Maths A" 2022
run_x x-ens_mp_maths_2022 2022_MP_SUJET_MATHS_B_X.pdf 2022_MP_RAPPORT_MATHS_B_X.pdf "Maths B" 2022

# X Maths B — 2023 : rapport présent, sujet à collecter sur SCEI
# run_x x-ens_mp_maths_2023 2023_MP-MPI_SUJET_MATHS_B_X.pdf 2023_MP-MPI_RAPPORT_MATHS_B_X.pdf "Maths B" 2023

# X Maths B — 2024 : rapport présent, sujet à collecter sur SCEI
# run_x x-ens_mp_maths_2024 2024_MP-MPI_SUJET_MATHS_B_X.pdf 2024_MP-MPI_RAPPORT_MATHS_B_X.pdf "Maths B" 2024

echo
echo "Terminé. Corrigés dans corriges/."
echo "Pour les années 2023/2024 : ajouter les sujets PDF manquants et décommenter les run_x."
