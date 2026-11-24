"""Documents écrits du second concours, classés par discipline par la banque des ENS.

Index : https://banques-ecoles.fr/cms/filieres-universitaires-second-concours-scientifique/les-annales-et-rapports-des-jurys-2/
"""

from ..banques import EpreuveExterne

_RACINE = "https://banques-ecoles.fr/cms/wp-content"


def ecrit(annee: int, matiere: str, sujet: str, rapport: str | None = None) -> EpreuveExterne:
    return EpreuveExterne(
        "ENS de Lyon",
        "Second concours",
        matiere,
        annee,
        f"{_RACINE}/{sujet}",
        f"{_RACINE}/{rapport}" if rapport else None,
    )
