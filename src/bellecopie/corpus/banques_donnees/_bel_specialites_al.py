"""Écrits de spécialité de lettres et sciences humaines de la BEL Lyon."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"


def ecrits_de_specialite(
    annee: int, fascicule: str, options: list[tuple[str, int, str, str]]
) -> list[EpreuveExterne]:
    return [
        EpreuveExterne(
            "BEL",
            "AL",
            matiere,
            annee,
            f"{_LYON}/{fascicule}#page={page}",
            f"{_LYON}/{rapport}",
            lien_seulement=True,
            sujet_provenance=provenance,
        )
        for matiere, page, rapport, provenance in options
    ]
