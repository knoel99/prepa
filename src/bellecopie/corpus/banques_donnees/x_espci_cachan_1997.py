"""Écrits de mathématiques X–ESPCI (PC) et X–ENS Cachan (PSI) de 1997."""

from ..banques import DocumentComplementaire
from ._x_espci_cachan import composition_psi, compositions_pc

EPREUVES = [
    *compositions_pc(1997, "7014e0b6f8e08c06ac54", "f801597a39be0d288206"),
    composition_psi(
        1997,
        "667cd872d5bb1662ff04",
        (
            "Le fac-similé de Sujets et Corrigés porte la mention « Cachan et Polytechnique », "
            "le logo de l’ENS et le millésime 1997. La notice UPS et les annales de la "
            "session identifient la filière PSI."
        ),
        DocumentComplementaire(
            "sujet",
            "Notice de l’ouvrage d’annales de la session 1997 (Springer)",
            "https://link.springer.com/book/9783540639152",
        ),
    ),
]
