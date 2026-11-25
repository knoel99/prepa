"""Écrits de modélisation et de sciences industrielles de la banque X–Cachan en 2010."""

from ..banques import DocumentComplementaire
from ._x_ens_psi import ecrit_psi

EPREUVES = [
    ecrit_psi(
        2010,
        "Modélisation",
        "https://cortial.net/fichiers/ecrits2010/X-ENS10psi-modelisation.pdf",
        provenance=(
            "Le sujet traite du contrôle actif des vibrations dans les machines à "
            "réluctance variable. Le fonds Cortial fournit séparément un cahier de "
            "figures de neuf pages."
        ),
        complements=(
            DocumentComplementaire(
                "sujet",
                "Cahier de figures de l’épreuve (9 pages)",
                "https://cortial.net/fichiers/ecrits2010/X-ENS10psi-modelisation-fig.pdf",
            ),
        ),
    ),
    ecrit_psi(
        2010,
        "Sciences industrielles",
        "https://groupe-reussite.fr/ressources/wp-content/uploads/Annales/x-ens/si/"
        "sujet-polytechnique-ens-si-psi-2010.pdf",
        provenance=(
            "Le cahier de 24 pages porte sur la transmission automobile 4Motion. La "
            "couverture porte la référence CX0614."
        ),
    ),
]
