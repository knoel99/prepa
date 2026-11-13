"""Assistant des fichiers `centrale_<annee>.py` (Concours Centrale-Supélec, sessions ≤ 2025)."""

from __future__ import annotations

from ..banques import EpreuveExterne

_BASE = "https://www.concours-centrale-supelec.fr/sites/default/files"


def centrale(
    annee: int, filiere: str, matiere: str, chemin: str, rapport: str | None
) -> EpreuveExterne:
    """Épreuve Centrale-Supélec : `chemin` est relevé tel quel sur la page sujets-rapports.

    Le dépôt n'a pas de motif (`documents/M062.pdf`, `2025-01/M055.pdf`,
    `documents/2015-106.pdf` pour un sujet 2017) : chaque chemin a été vérifié sur la page
    de garde. Le rapport de jury est celui de la filière (toutes épreuves, 55 à 162 pages).
    """
    return EpreuveExterne("Centrale-Supélec", filiere, matiere, annee, f"{_BASE}/{chemin}", rapport)
