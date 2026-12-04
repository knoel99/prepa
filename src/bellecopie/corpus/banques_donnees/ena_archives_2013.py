"""Énoncé de culture générale reproduit dans le rapport du jury ENA 2013."""

from ..banques import EpreuveExterne

_RAPPORT = (
    "https://www.polynesie-francaise.gouv.fr/contenu/telechargement/20749/110190/"
    "file/Rap-jury_ccrs-ENA_2013.pdf"
)
EPREUVES = [
    EpreuveExterne(
        "ENA",
        "Externe",
        "Culture générale",
        2013,
        _RAPPORT + "#page=22",
        _RAPPORT,
        sujet_provenance="Énoncé transcrit dans le rapport officiel du jury de la session.",
    )
]
