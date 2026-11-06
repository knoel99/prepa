"""Configuration centralisée : chemins du projet et lecture de l'environnement.

Point de vérité unique des chemins. Tout vit sous `data/` :
- `data/sources/`   : entrées (annales = sujets + rapports ; programmes officiels) ;
- `data/generated/` : sorties (copies, sujets générés, évaluations, figures).
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Racine du dépôt (deux niveaux au-dessus de ce fichier : src/bellecopie/config.py -> repo).
ROOT = Path(__file__).resolve().parents[2]


def _resolve_dir(parent: Path, current: str, legacy: str | None = None) -> Path:
    """Renvoie le chemin canonique, avec repli sur l'ancien nom si le nouveau n'existe pas."""
    path = parent / current
    if path.exists() or legacy is None:
        return path
    legacy_path = parent / legacy
    return legacy_path if legacy_path.exists() else path


# Entrées (data/sources).
SOURCES_DIR = ROOT / "data" / "sources"
ANNALES_DIR = SOURCES_DIR / "annales"  # sujets + rapports de jury
PROGRAMMES_DIR = SOURCES_DIR / "programmes"  # programmes officiels MPSI / MP
CAPACITY_SOURCES_DIR = _resolve_dir(SOURCES_DIR, "capacity", "capacite")

# Sorties (data/generated).
GENERATED_DIR = ROOT / "data" / "generated"
# Plus de repli legacy sur `corriges/` : ce nom désigne désormais les corrigés publiés.
COPIES_DIR = GENERATED_DIR / "copies"
# Corrigés publiés (brut + guidé + revue + .meta.json), contrat docs/CORRIGES.md.
CORRIGES_DIR = GENERATED_DIR / "corriges"
SUBJECTS_DIR = _resolve_dir(GENERATED_DIR, "subjects", "sujets")
EVALUATIONS_DIR = GENERATED_DIR / "evaluations"  # comparaisons + évaluations de copies
CHARTS_DIR = _resolve_dir(GENERATED_DIR, "charts", "graphiques")
CAPACITY_RESULTS_DIR = _resolve_dir(GENERATED_DIR, "capacity", "capacite")
LOGS_DIR = GENERATED_DIR / "logs"

# Alias de transition (à retirer une fois les imports migrés).
CAPACITE_DIR = CAPACITY_SOURCES_DIR
SUJETS_DIR = SUBJECTS_DIR
GRAPHIQUES_DIR = CHARTS_DIR
CAPACITE_RESULTATS_DIR = CAPACITY_RESULTS_DIR

# Doctrine et conclusions (versionnées, sans citation protégée).
DOCS_DIR = ROOT / "docs"
BAREME = DOCS_DIR / "BAREME.md"

# Bascule de millésime des programmes : réforme 2021 appliquée à partir de la session 2023.
# Une épreuve d'année <= MILLESIME_BASCULE utilise le programme 2013 ; au-delà, le 2021.
MILLESIME_BASCULE = 2022

# Dernière session d'annales ingérable (ingest_annales, campagnes). À mettre à jour chaque rentrée.
ANNEE_MAX = 2026


def env_projet(suffixe: str, defaut: str | None = None) -> str | None:
    """Variable BELLECOPIE_<suffixe>, avec repli sur l'ancien préfixe PREPA_<suffixe>."""
    return os.getenv(f"BELLECOPIE_{suffixe}") or os.getenv(f"PREPA_{suffixe}", defaut)


# Modèles par défaut (surchargés par .env).
ANTHROPIC_MODEL = env_projet("ANTHROPIC_MODEL", "claude-opus-4-8")
FABLE_MODEL = env_projet("FABLE_MODEL", "claude-fable-5")
SONNET_MODEL = env_projet("SONNET_MODEL", "claude-sonnet-4-6")
HAIKU_MODEL = env_projet("HAIKU_MODEL", "claude-haiku-4-5")
MISTRAL_OCR_MODEL = env_projet("MISTRAL_OCR_MODEL", "mistral-ocr-latest")

# Fournisseurs compatibles OpenAI : trois paliers (small/medium/large) par distributeur,
# définis dans le registre `src/bellecopie/llm/openai_compat.py` (base_url, clés, tarifs, modes
# de réflexion). Chaque modèle de palier est surchargeable par BELLECOPIE_MODEL_<PROVIDER>_<TIER>
# (ex. BELLECOPIE_MODEL_OPENAI_LARGE=gpt-5.5-pro ; ancien préfixe PREPA_ accepté en repli).


def require_env(name: str) -> str:
    """Renvoie une variable d'environnement obligatoire ou lève une erreur explicite."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variable d'environnement {name} manquante. "
            f"Copiez .env.example en .env et renseignez vos clés."
        )
    return value
