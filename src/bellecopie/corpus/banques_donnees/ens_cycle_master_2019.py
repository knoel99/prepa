"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2019."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2019,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2019_SE2C_MATHS_Francais_V2.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2019_RE_2C_MATHS_Francais.pdf",
        sujet_provenance=(
            "Les candidats résument en 360 mots un texte de Marc Chopplet puis choisissent "
            "une des deux réflexions proposées. Les deux liens de rapport écrit du portail "
            "renvoient au même fichier."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 1",
        2019,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2019_SE2C_MATHS_Maths1.pdf",
        None,
        sujet_provenance=(
            "Le cahier 2C9121 porte la mention Mathématiques 1 et le nom des deux écoles. "
            "La durée indiquée est de cinq heures."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 2",
        2019,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2019_SE2C_MATHS_Maths2.pdf",
        None,
        sujet_provenance=(
            "La garde du cahier 2C9122 annonce cinq heures. Les candidats choisissent entre "
            "probabilités et statistiques et analyse numérique."
        ),
    ),
]
