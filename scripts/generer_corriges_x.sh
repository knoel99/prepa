#!/usr/bin/env bash
# Génère les corrigés des épreuves X MP disponibles (Maths A/B, Physique, Informatique A).
#
# Lanceur mince : il boucle sur années × matières et délègue TOUT au package —
# résolution sujet/rapport/programme et sélection du millésime sont faites par
# `prepa corriger --niveau jury` (corpus.index + corpus.millesime). Les épreuves dont le
# sujet ou le rapport manque sont sautées proprement (message [skip]).
#
# Prérequis : `prepa` installé (pip install -e .) et ANTHROPIC_API_KEY dans .env.
# Usage :
#   bash scripts/generer_corriges_x.sh                       # tout ce qui est disponible
#   bash scripts/generer_corriges_x.sh --matiere "Maths A"   # filtre par matière
#   bash scripts/generer_corriges_x.sh --annee 2023          # filtre par année
#   bash scripts/generer_corriges_x.sh --provider opus --effort high --niveau jury
set -euo pipefail

PROVIDER="${PROVIDER:-opus}"
EFFORT="${EFFORT:-high}"
NIVEAU="${NIVEAU:-jury}"
FILTRE_MATIERE=""
FILTRE_ANNEE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --provider) PROVIDER="$2";      shift 2 ;;
    --effort)   EFFORT="$2";        shift 2 ;;
    --niveau)   NIVEAU="$2";        shift 2 ;;
    --matiere)  FILTRE_MATIERE="$2"; shift 2 ;;
    --annee)    FILTRE_ANNEE="$2";  shift 2 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

MATIERES=("Maths A" "Maths B" "Physique" "Informatique A")
ANNEES=(2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 2021 2022 2023 2024)

for MATIERE in "${MATIERES[@]}"; do
  [[ -n "$FILTRE_MATIERE" && "$FILTRE_MATIERE" != "$MATIERE" ]] && continue
  for ANNEE in "${ANNEES[@]}"; do
    [[ -n "$FILTRE_ANNEE" && "$FILTRE_ANNEE" != "$ANNEE" ]] && continue
    echo
    echo "=== X $MATIERE $ANNEE (niveau $NIVEAU) ==="
    prepa corriger --niveau "$NIVEAU" \
      --concours "X-ENS" --filiere MP --matiere "$MATIERE" --annee "$ANNEE" \
      --provider "$PROVIDER" --effort "$EFFORT"
  done
done

echo
echo "Terminé. Corrigés dans data/generated/corriges/."
echo "Fichiers manquants : lancer d'abord  prepa corpus  puis  prepa convert --batch"
