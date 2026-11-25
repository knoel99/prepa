"""Écrits et oraux du concours cycle master, session 2024."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques",
        2024,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2024_Maths_2A%20Maths.pdf",
        None,
        sujet_provenance=(
            "La garde nomme les ENS Paris-Saclay et Rennes. Le 27 février 2024, les candidats "
            "disposent de cinq heures pour deux problèmes indépendants, l’un d’algèbre et "
            "l’autre d’analyse dans un espace de Hilbert."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2024,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2024_Fran%C3%A7ais_2A%20Maths.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2024_Rapport%20fran%C3%A7ais_2A%20Maths_ECRIT.pdf",
        sujet_provenance=(
            "Le sujet des ENS Paris-Saclay et Rennes porte sur La Légitimité démocratique de "
            "Pierre Rosanvallon. Le 27 février 2024, les candidats disposent de trois heures "
            "pour un résumé et un développement au choix."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Cycle master anglais",
        "Anglais de spécialité (dossier thématique A)",
        2024,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Anglais/2024_Sujet_2A%20anglais_%C3%A9preuve%20th%C3%A9matique_sujet%20A.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Anglais/2024_Rapport_2A%20anglais_%C3%A9preuve%20th%C3%A9matique.pdf",
        sujet_provenance=(
            "Le sujet A porte sur les genres de la communication professionnelle. Le document "
            "de deux pages donne la consigne et les références des trois extraits adaptés. "
            "L’exposé se fait en français, après deux heures de préparation. Les extraits "
            "distribués restent à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Cycle master anglais",
        "Anglais de spécialité (dossier thématique B)",
        2024,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Anglais/2024_Sujet_2A%20anglais_%C3%A9preuve%20th%C3%A9matique_sujet%20B.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Anglais/2024_Rapport_2A%20anglais_%C3%A9preuve%20th%C3%A9matique.pdf",
        sujet_provenance=(
            "Le sujet B porte sur les métaphores dans les discours de spécialité. Le document "
            "de deux pages donne la consigne et les références des trois extraits adaptés. "
            "L’exposé se fait en français, après deux heures de préparation. Les extraits "
            "distribués restent à retrouver."
        ),
    ),
]
