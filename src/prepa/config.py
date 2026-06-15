"""Configuration centralisée : chemins du projet et lecture de l'environnement.

Point de vérité unique des chemins. Tout vit sous `data/` :
- `data/sources/`   : entrées (annales = sujets + rapports ; programmes officiels) ;
- `data/generated/` : sorties (corrigés, sujets générés, évaluations, figures).
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Racine du dépôt (deux niveaux au-dessus de ce fichier : src/prepa/config.py -> repo).
ROOT = Path(__file__).resolve().parents[2]

# Entrées (data/sources).
SOURCES_DIR = ROOT / "data" / "sources"
ANNALES_DIR = SOURCES_DIR / "annales"        # sujets + rapports de jury
PROGRAMMES_DIR = SOURCES_DIR / "programmes"  # programmes officiels MPSI / MP
CAPACITE_DIR = SOURCES_DIR / "capacite"      # jeux de problèmes à réponse fermée (benchmark capacité)

# Compat : ancien nom (rapports-jury) encore référencé par du code historique.
RAPPORTS_DIR = ANNALES_DIR

# Sorties (data/generated).
GENERATED_DIR = ROOT / "data" / "generated"
# Copies IA générées (corrigés quand le rapport du jury est injecté). Le dossier garde son
# nom historique « corriges » ; les fichiers, eux, sont préfixés « copie_ ».
COPIES_DIR = GENERATED_DIR / "corriges"
CORRIGES_DIR = COPIES_DIR                         # alias rétro-compatible (déprécié)
SUJETS_DIR = GENERATED_DIR / "sujets"             # sujets d'entraînement générés
EVALUATIONS_DIR = GENERATED_DIR / "evaluations"   # comparaisons + évaluations de copies
GRAPHIQUES_DIR = GENERATED_DIR / "graphiques"     # figures de campagne
CAPACITE_RESULTATS_DIR = GENERATED_DIR / "capacite"  # sorties brutes + scores du benchmark capacité

# Doctrine et conclusions (versionnées, sans citation protégée).
DOCS_DIR = ROOT / "docs"
BAREME = DOCS_DIR / "BAREME.md"

# Bascule de millésime des programmes : réforme 2021 appliquée à partir de la session 2023.
# Une épreuve d'année <= MILLESIME_BASCULE utilise le programme 2013 ; au-delà, le 2021.
MILLESIME_BASCULE = 2022

# Modèles par défaut (surchargés par .env).
ANTHROPIC_MODEL = os.getenv("PREPA_ANTHROPIC_MODEL", "claude-opus-4-8")
FABLE_MODEL = os.getenv("PREPA_FABLE_MODEL", "claude-fable-5")
SONNET_MODEL = os.getenv("PREPA_SONNET_MODEL", "claude-sonnet-4-6")
HAIKU_MODEL = os.getenv("PREPA_HAIKU_MODEL", "claude-haiku-4-5")
MISTRAL_OCR_MODEL = os.getenv("PREPA_MISTRAL_OCR_MODEL", "mistral-ocr-latest")

# Fournisseurs compatibles OpenAI : trois paliers (small/medium/large) par distributeur,
# définis dans le registre `src/prepa/llm/openai_compat.py` (base_url, clés, tarifs, modes
# de réflexion). Chaque modèle de palier est surchargeable par PREPA_MODEL_<PROVIDER>_<TIER>
# (ex. PREPA_MODEL_OPENAI_LARGE=gpt-5.5-pro).


def require_env(name: str) -> str:
    """Renvoie une variable d'environnement obligatoire ou lève une erreur explicite."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variable d'environnement {name} manquante. "
            f"Copiez .env.example en .env et renseignez vos clés."
        )
    return value
