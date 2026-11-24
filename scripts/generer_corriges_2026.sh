#!/usr/bin/env bash
# Génère les corrigés LaTeX + PDF des 12 épreuves écrites scientifiques X / X-ENS 2026
# (filières MP, MPI, PC ; la PSI ne compose à l'X que l'épreuve commune Informatique B).
#
# Lanceur mince : la résolution sujet + programme du bon millésime est faite par le
# package (`corpus.index` + `corpus.millesime`), le format LaTeX et la compilation PDF
# par `generation.latex`. Une épreuve dont le sujet manque est sautée proprement.
#
# Niveau « programme » et non « jury » : les rapports de jury 2026 ne sont pas publiés
# (automne 2026). Les documents produits sont donc des copies IA ancrées sur le
# programme officiel, pas des corrigés calés sur le rapport — la méta le dit
# (champ "type"). Relancer au niveau `jury` à la publication des rapports.
#
# Le concours indiqué reprend la page de garde de chaque sujet : « X-ENS » quand les ENS
# figurent au bandeau, « X » sinon (Maths B, Physique et SI, Physique A).
#
# Usage :
#   bash scripts/generer_corriges_2026.sh                     # les 12
#   bash scripts/generer_corriges_2026.sh --matiere "Chimie A"
#   NIVEAU=jury bash scripts/generer_corriges_2026.sh         # quand les rapports sortiront
set -euo pipefail

PROVIDER="${PROVIDER:-opus}"
EFFORT="${EFFORT:-high}"
NIVEAU="${NIVEAU:-programme}"
STYLE="${STYLE:-concours}"
FILTRE_MATIERE=""
FORCE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --force)    FORCE=1;             shift   ;;
    --provider) PROVIDER="$2";       shift 2 ;;
    --effort)   EFFORT="$2";         shift 2 ;;
    --niveau)   NIVEAU="$2";         shift 2 ;;
    --style)    STYLE="$2";          shift 2 ;;
    --matiere)  FILTRE_MATIERE="$2"; shift 2 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

# concours|filière|matière — l'ordre est celui du calendrier des écrits 2026.
EPREUVES=(
  "X-ENS|MP|Maths A"
  "X|MP|Maths B"
  "X-ENS|MP|Physique"
  "X|MP|Physique et SI"
  "X-ENS|MP|Informatique A"
  "X-ENS|MP-PC-PSI|Informatique B"
  "X-ENS|MPI|Physique MPI"
  "X-ENS|MPI|Informatique C"
  "X-ENS|PC|Maths PC"
  "X|PC|Physique A"
  "X-ENS|PC|Physique B"
  "X-ENS|PC|Chimie A"
)

# Slug d'épreuve : on interroge la source de vérité (corpus.index.slug) plutôt que de la
# réimplémenter en shell — c'est elle qui nomme les fichiers produits.
SLUG() {
  python -c 'import sys; from bellecopie.corpus.index import slug; print(slug(sys.argv[1], sys.argv[2], sys.argv[3], 2026))' "$1" "$2" "$3"
}

for LIGNE in "${EPREUVES[@]}"; do
  IFS='|' read -r CONCOURS FILIERE MATIERE <<< "$LIGNE"
  [[ -n "$FILTRE_MATIERE" && "$FILTRE_MATIERE" != "$MATIERE" ]] && continue
  # Idempotent, comme `bellecopie corpus` : une épreuve déjà produite est sautée, si bien
  # qu'une reprise après interruption (crédit épuisé, coupure) ne régénère que le reste.
  # On teste le PDF : le .tex reste quand pdflatex échoue, l'épreuve serait sautée sans PDF.
  if [[ -z "$FORCE" ]] && compgen -G "data/generated/copies/copie_*$(SLUG "$CONCOURS" "$FILIERE" "$MATIERE")*_latex.pdf" > /dev/null; then
    echo "  [déjà produit] $MATIERE"
    continue
  fi
  echo
  echo "=== $CONCOURS $FILIERE $MATIERE 2026 (niveau $NIVEAU, LaTeX) ==="
  bellecopie copie --niveau "$NIVEAU" \
    --concours "$CONCOURS" --filiere "$FILIERE" --matiere "$MATIERE" --annee 2026 \
    --provider "$PROVIDER" --effort "$EFFORT" --style "$STYLE" \
    --format latex --max-tokens 128000 --suffixe "_latex"
done

echo
echo "Terminé. .tex et .pdf dans data/generated/copies/."
