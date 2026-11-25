"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2020."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2020,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2020_Sujet_2C_Maths_Francais.pdf",
        None,
        sujet_provenance=(
            "Le sujet porte sur « L’effacement programmé de l’ailleurs » de Thierry Paquot. "
            "Il demande un résumé de 220 mots et un développement au choix."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques",
        2020,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2020_Sujet_2C_Maths_Maths.pdf",
        None,
        sujet_provenance=(
            "Les ENS Paris-Saclay et Rennes demandent de traiter deux problèmes "
            "indépendants en cinq heures. Les candidats peuvent choisir dans quel ordre les "
            "aborder."
        ),
    ),
]
