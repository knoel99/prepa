"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2021."""

from ..banques import DocumentComplementaire, EpreuveExterne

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
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2021,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2021_Sujet_2C_Maths_Francais.pdf",
        modalite="écrit",
        lien_seulement=True,
        sujet_provenance=(
            "La garde nomme Paris-Saclay et Rennes. Le feuillet demande un résumé de "
            "250 mots et un commentaire imposé sur les libertés et la protection d’autrui. "
            "Paris-Saclay l’a classé parmi ses annales de première année."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Calendrier du second concours de mathématiques, page 2",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/CONCOURS_2021/Modalit%C3%A9s%20d%27inscription_2C_2021.pdf#page=2",
            ),
        ),
    ),
]
