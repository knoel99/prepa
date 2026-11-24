"""Documents officiels du concours de design de Cachan et de Paris-Saclay."""

from ..banques import EpreuveExterne

_PDF = "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_Design/"


def design(
    annee: int, matiere: str, sujet: str, rapport: str | None, precision: str
) -> EpreuveExterne:
    return EpreuveExterne(
        "ENS Paris-Saclay",
        "Design",
        matiere,
        annee,
        _PDF + sujet,
        _PDF + rapport if rapport else None,
        sujet_provenance=precision,
    )
