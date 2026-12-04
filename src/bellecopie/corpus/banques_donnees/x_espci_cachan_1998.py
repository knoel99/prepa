"""Écrits de mathématiques X–ESPCI (PC) et X–ENS Cachan (PSI) de 1998."""

from ..banques import DocumentComplementaire
from ._x_espci_cachan import composition_psi, compositions_pc

EPREUVES = [
    *compositions_pc(1998, "acf82277baebe43d2fd8", "7904817e0cf465ac1c31"),
    composition_psi(
        1998,
        "df6ef9b3036f34201598",
        (
            "Le fac-similé de Sujets et Corrigés porte les logos de l’ENS et de l’École "
            "polytechnique et le millésime 1998. La notice UPS et les annales de la session "
            "rattachent la composition à Cachan et à la filière PSI."
        ),
        DocumentComplementaire(
            "sujet",
            "Notice de l’ouvrage d’annales de la session 1998 (Springer)",
            "https://link.springer.com/book/9783540656753",
        ),
    ),
]
