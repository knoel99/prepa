"""Mathématiques D (Ulm), session 2025, filière MP."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2025,
        f"{_PSL}/2025.mathsd.pdf",
        f"{_BANQUE}/2025/11/Rapport_ECRIT_Maths_D_2025.pdf",
    ),
]
