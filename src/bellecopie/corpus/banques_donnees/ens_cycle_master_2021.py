"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques",
        2021,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2021_Sujet_2C_Maths_Maths.pdf",
        None,
        sujet_provenance=(
            "La garde nomme les deux ENS et fixe la durée à cinq heures. Le sujet comprend "
            "une partie d’algèbre et une partie d’analyse."
        ),
    ),
]
