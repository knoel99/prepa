"""Écrits de mathématiques X–ESPCI (PC) et X–ENS Cachan (PSI) de 1999."""

from ..banques import DocumentComplementaire
from ._x_espci_cachan import composition_psi, compositions_pc

EPREUVES = [
    *compositions_pc(1999, "a45a50d9347e26def48d", "5e28a4bc6abc5e0c325c"),
    composition_psi(
        1999,
        "1e8b52f4d4863ee3e854",
        (
            "La garde du fac-similé de Sujets et Corrigés porte les logos ENS et Polytechnique, "
            "la durée de quatre heures et les codes 950 613 et J. 6151. Elle ne donne pas de "
            "date lisible. La notice UPS identifie le sujet sur la méthode de Laplace et le "
            "calendrier ministériel confirme le concours commun PSI de 1999."
        ),
        DocumentComplementaire(
            "sujet",
            "Calendrier des concours, Bulletin officiel de l’Éducation nationale",
            "https://www.education.gouv.fr/bo/BoAnnexes/1998/46/46.pdf",
        ),
    ),
]
