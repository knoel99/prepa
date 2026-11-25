"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2018."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2018_SE_2C_Maths_Francais.pdf",
        None,
        sujet_provenance=(
            "Le sujet demande un résumé de 360 mots et un développement au choix. Le texte "
            "de Philippe Bihouix s’intitule « Le mythe de la technologie salvatrice »."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 1",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2018_SE_2C_Maths_Maths1.pdf",
        None,
        sujet_provenance=(
            "Le cahier 2C8121 porte la mention Mathématiques 1. La durée indiquée sur la "
            "garde est de cinq heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 2",
        2018,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2018_SE_2C_Maths_Maths2.pdf",
        None,
        sujet_provenance=(
            "La garde du cahier 2C8122 indique une épreuve de cinq heures. Le candidat "
            "choisit entre probabilités et statistique et analyse numérique."
        ),
    ),
]
