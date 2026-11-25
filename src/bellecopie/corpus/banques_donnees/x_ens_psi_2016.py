"""Écrits des concours X et ENS en PSI, session 2016."""

from ..banques import DocumentComplementaire
from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2016,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2016_Sujet_1C_PSI_Maths.pdf",
    ),
    ecrit_psi(
        2016,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2016_Sujet_1C_PSI_Modelisation.pdf",
        complements=(
            DocumentComplementaire(
                "sujet",
                "Sujet et feuilles du document-réponse, figures A à C (WikiPrépa, 16 pages)",
                "https://wikiprepa.fr/concours/data/x-ens_modelisation_psi_2016.pdf",
            ),
        ),
    ),
    ecrit_psi(
        2016,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2016_Sujet_1C_PSI_Physique.pdf",
    ),
    ecrit_psi(
        2016,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2016_Sujet_1C_PSI_Science-indurstrielle.pdf",
    ),
]
