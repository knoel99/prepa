"""Épreuve facultative d’anglais du brevet d’initiation aéronautique, 2025."""

from ..banques import EpreuveExterne

_EDUSCOL = "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/"

EPREUVES = [
    EpreuveExterne(
        "BIA",
        "Facultatif",
        "Anglais",
        2025,
        _EDUSCOL + "concours-examens/18530/18530-25-angbiame1-copie.pdf",
    ),
]
