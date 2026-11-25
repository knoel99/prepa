"""Écrits et oraux du concours cycle master, session 2023."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2023_sujet_%C3%A9crit_Maths_2A%20Maths.pdf",
        None,
        sujet_provenance=(
            "L’ENS Paris-Saclay publie ce sujet de cinq heures dans les annales de son concours "
            "en deuxième année. Les huit pages imprimées portent sur les coefficients d’un "
            "diviseur de polynôme, les opérateurs compacts et l’opérateur de Hardy. Le fichier "
            "comprend aussi deux feuillets liminaires."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2023_sujet%202A%20Maths_Francais.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2023_rapport_oral_Francais_2A%20Maths.pdf",
        sujet_provenance=(
            "Le cahier des ENS Paris-Saclay et Rennes propose un texte de Giuseppe Rensi "
            "extrait de Contre le travail, un résumé et deux sujets de commentaire au choix. La "
            "garde et la notice attestent une composition écrite de trois heures le 24 mars. Le "
            "rapport classé à l’oral par l’index commente bien ce résumé et ces questions."
        ),
    ),
]
