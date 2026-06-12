#!/usr/bin/env bash
# Génère les corrigés des épreuves X MP présentes dans rapports-jury/.
# Couvre : Maths A, Maths B, Physique, Informatique A — années 2019-2024.
#
# Prérequis : `prepa` installé (pip install -e .) et ANTHROPIC_API_KEY dans .env.
# Usage :
#   bash scripts/generer_corriges_x.sh                          # tout ce qui est disponible
#   bash scripts/generer_corriges_x.sh --matiere "Maths A"      # filtre par matière
#   bash scripts/generer_corriges_x.sh --annee 2023             # filtre par année
#   bash scripts/generer_corriges_x.sh --provider opus --effort high
#
# Sélection du programme par année :
#   ≤ 2022 → programme 2013 (MPSI + MP)
#   ≥ 2023 → programme 2021 (MPSI + MP) si disponible, sinon 2013 en fallback
set -euo pipefail

PROVIDER="${PROVIDER:-opus}"
EFFORT="${EFFORT:-high}"
FILTRE_MATIERE=""
FILTRE_ANNEE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --provider)  PROVIDER="$2";         shift 2 ;;
    --effort)    EFFORT="$2";            shift 2 ;;
    --matiere)   FILTRE_MATIERE="$2";    shift 2 ;;
    --annee)     FILTRE_ANNEE="$2";      shift 2 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

# ---------------------------------------------------------------------------
# Programmes
# ---------------------------------------------------------------------------
PROG_MATHS_MPSI_2013=programmes/programme_mpsi_maths.md
PROG_MATHS_MP_2013=programmes/programme_mp_maths.md
PROG_MATHS_MPSI_2021=programmes/programme_mpsi_maths_2021.md
PROG_MATHS_MP_2021=programmes/programme_mp_maths_2021.md

PROG_PHYS_MPSI_2013=programmes/programme_mpsi_physique.md
PROG_PHYS_MP_2013=programmes/programme_mp_physique.md
PROG_PHYS_MPSI_2021=programmes/programme_mpsi_physique_2021.md
PROG_PHYS_MP_2021=programmes/programme_mp_physique_2021.md

PROG_INFO_MPSI_2013=programmes/programme_mpsi_info.md
PROG_INFO_MP_2013=programmes/programme_mp_info.md
PROG_INFO_MPSI_2021=programmes/programme_mpsi_info_2021.md
PROG_INFO_MP_2021=programmes/programme_mp_info_2021.md

# Sélectionne les programmes selon l'année (2013 ≤ 2022 ; 2021 sinon, avec fallback 2013)
progs_maths() {
  local annee=$1
  if [[ $annee -ge 2023 ]]; then
    if [[ -f "$PROG_MATHS_MPSI_2021" && -f "$PROG_MATHS_MP_2021" ]]; then
      echo "$PROG_MATHS_MPSI_2021" "$PROG_MATHS_MP_2021"
    else
      echo "[warn] Programmes maths 2021 absents, fallback sur 2013." >&2
      echo "$PROG_MATHS_MPSI_2013" "$PROG_MATHS_MP_2013"
    fi
  else
    echo "$PROG_MATHS_MPSI_2013" "$PROG_MATHS_MP_2013"
  fi
}

progs_physique() {
  local annee=$1
  if [[ $annee -ge 2023 ]]; then
    if [[ -f "$PROG_PHYS_MPSI_2021" && -f "$PROG_PHYS_MP_2021" ]]; then
      echo "$PROG_PHYS_MPSI_2021" "$PROG_PHYS_MP_2021"
    else
      echo "[warn] Programmes physique 2021 absents, fallback sur 2013." >&2
      echo "$PROG_PHYS_MPSI_2013" "$PROG_PHYS_MP_2013"
    fi
  else
    echo "$PROG_PHYS_MPSI_2013" "$PROG_PHYS_MP_2013"
  fi
}

progs_info() {
  local annee=$1
  if [[ $annee -ge 2023 ]]; then
    if [[ -f "$PROG_INFO_MPSI_2021" && -f "$PROG_INFO_MP_2021" ]]; then
      echo "$PROG_INFO_MPSI_2021" "$PROG_INFO_MP_2021"
    else
      echo "[warn] Programmes info 2021 absents, fallback sur 2013." >&2
      echo "$PROG_INFO_MPSI_2013" "$PROG_INFO_MP_2013"
    fi
  else
    echo "$PROG_INFO_MPSI_2013" "$PROG_INFO_MP_2013"
  fi
}

# ---------------------------------------------------------------------------
# Génération
# ---------------------------------------------------------------------------
run_x() {
  local DIR=$1 SUJET=$2 RAPPORT=$3 MATIERE="$4" ANNEE=$5
  shift 5
  local PROG_LIST=("$@")  # liste des fichiers programme à passer

  [[ -n "$FILTRE_MATIERE" && "$FILTRE_MATIERE" != "$MATIERE" ]] && return 0
  [[ -n "$FILTRE_ANNEE"   && "$FILTRE_ANNEE"   != "$ANNEE"   ]] && return 0

  local SUJET_PATH="rapports-jury/$DIR/$SUJET"
  local RAPPORT_PATH="rapports-jury/$DIR/$RAPPORT"

  if [[ ! -f "$SUJET_PATH" ]]; then
    echo "  [skip] Sujet manquant : $SUJET_PATH"
    return
  fi
  if [[ ! -f "$RAPPORT_PATH" ]]; then
    echo "  [skip] Rapport manquant : $RAPPORT_PATH"
    return
  fi

  # Vérifier que les programmes existent
  local prog_args=()
  for p in "${PROG_LIST[@]}"; do
    if [[ ! -f "$p" ]]; then
      echo "  [skip] Programme manquant : $p (lancer download_corpus.py + programme_ocr_mistral.py --batch)"
      return
    fi
    prog_args+=(--programme "$p")
  done

  echo
  echo "=== X $MATIERE $ANNEE ==="
  prepa corriger \
    --sujet     "$SUJET_PATH" \
    --rapport   "$RAPPORT_PATH" \
    "${prog_args[@]}" \
    --concours  "X-ENS" --filiere MP --matiere "$MATIERE" --annee "$ANNEE" \
    --provider  "$PROVIDER" --effort "$EFFORT"
}

# ---------------------------------------------------------------------------
# Maths A (XLSR/XLCR — épreuve commune X+ENS)
# ---------------------------------------------------------------------------
for ANNEE in 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024; do
  read -ra PROGS <<< "$(progs_maths $ANNEE)"
  if [[ $ANNEE -ge 2023 ]]; then
    run_x "x-ens_mp_maths_${ANNEE}" \
      "${ANNEE}_MP-MPI_SUJET_MATHS_A_X.pdf" \
      "${ANNEE}_MP-MPI_RAPPORT_MATHS_A_X.pdf" \
      "Maths A" "$ANNEE" "${PROGS[@]}"
  else
    run_x "x-ens_mp_maths_${ANNEE}" \
      "${ANNEE}_MP_SUJET_MATHS_A_X.pdf" \
      "${ANNEE}_MP_RAPPORT_MATHS_A_X.pdf" \
      "Maths A" "$ANNEE" "${PROGS[@]}"
  fi
done

# ---------------------------------------------------------------------------
# Maths B (X uniquement)
# ---------------------------------------------------------------------------
for ANNEE in 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024; do
  read -ra PROGS <<< "$(progs_maths $ANNEE)"
  if [[ $ANNEE -ge 2023 ]]; then
    run_x "x-ens_mp_maths_${ANNEE}" \
      "${ANNEE}_MP-MPI_SUJET_MATHS_B_X.pdf" \
      "${ANNEE}_MP-MPI_RAPPORT_MATHS_B_X.pdf" \
      "Maths B" "$ANNEE" "${PROGS[@]}"
  else
    run_x "x-ens_mp_maths_${ANNEE}" \
      "${ANNEE}_MP_SUJET_MATHS_B_X.pdf" \
      "${ANNEE}_MP_RAPPORT_MATHS_B_X.pdf" \
      "Maths B" "$ANNEE" "${PROGS[@]}"
  fi
done

# ---------------------------------------------------------------------------
# Physique (XULSR/XULCR — épreuve commune X+ENS)
# ---------------------------------------------------------------------------
for ANNEE in 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024; do
  read -ra PROGS <<< "$(progs_physique $ANNEE)"
  run_x "x_mp_physique" \
    "${ANNEE}_MP_SUJET_PHYSIQUE_X.pdf" \
    "${ANNEE}_MP_RAPPORT_PHYSIQUE_X.pdf" \
    "Physique" "$ANNEE" "${PROGS[@]}"
done

# ---------------------------------------------------------------------------
# Informatique A (XULSR/XULCR — épreuve commune X+ENS)
# ---------------------------------------------------------------------------
for ANNEE in 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022; do
  read -ra PROGS <<< "$(progs_info $ANNEE)"
  run_x "x_mp_info" \
    "${ANNEE}_MP_SUJET_INFO_A_X.pdf" \
    "${ANNEE}_MP_RAPPORT_INFO_A_X.pdf" \
    "Informatique A" "$ANNEE" "${PROGS[@]}"
done
for ANNEE in 2023 2024; do
  read -ra PROGS <<< "$(progs_info $ANNEE)"
  run_x "x_mp_info" \
    "${ANNEE}_MP-MPI_SUJET_INFO_A_X.pdf" \
    "${ANNEE}_MP-MPI_RAPPORT_INFO_A_X.pdf" \
    "Informatique A" "$ANNEE" "${PROGS[@]}"
done

echo
echo "Terminé. Corrigés dans corriges/."
echo "Fichiers manquants : lancer d'abord python scripts/download_corpus.py"
echo "Programmes PDF → MD : python scripts/programme_ocr_mistral.py --batch"
