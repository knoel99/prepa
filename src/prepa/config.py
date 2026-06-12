"""Configuration centralisée : chemins du projet et lecture de l'environnement."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# Racine du dépôt (deux niveaux au-dessus de ce fichier : src/prepa/config.py -> repo).
ROOT = Path(__file__).resolve().parents[2]

# Dossiers de données.
RAPPORTS_DIR = ROOT / "rapports-jury"   # sujets + rapports de jury (entrée)
PROGRAMMES_DIR = ROOT / "programmes"    # programmes officiels MPSI / MP (entrée)
CORRIGES_DIR = ROOT / "corriges"        # corrigés générés (sortie)
SUJETS_DIR = ROOT / "sujets"           # sujets générés (sortie)

# Modèles par défaut (surchargés par .env).
ANTHROPIC_MODEL = os.getenv("PREPA_ANTHROPIC_MODEL", "claude-opus-4-8")
FABLE_MODEL = os.getenv("PREPA_FABLE_MODEL", "claude-fable-5")
MISTRAL_OCR_MODEL = os.getenv("PREPA_MISTRAL_OCR_MODEL", "mistral-ocr-latest")


def require_env(name: str) -> str:
    """Renvoie une variable d'environnement obligatoire ou lève une erreur explicite."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variable d'environnement {name} manquante. "
            f"Copiez .env.example en .env et renseignez vos clés."
        )
    return value
