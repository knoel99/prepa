"""Fac-similés des sujets X et ENS, session 1856."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "Admission",
        "Géométrie descriptive (Paris)",
        1856,
        "https://www.numdam.org/item/NAM_1857_1_16__112_0.pdf#page=2",
        sujet_provenance="Énoncé publié dans un recueil historique.",
    ),
    EpreuveExterne(
        "X",
        "Admission",
        "Composition française (Paris)",
        1856,
        "https://www.numdam.org/item/NAM_1857_1_16__112_0.pdf#page=3",
        sujet_provenance="Énoncé publié dans un recueil historique.",
    ),
]
