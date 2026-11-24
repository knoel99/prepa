"""Écrits des concours X et ENS en PSI, session 2022."""

from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2022,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Sujet_Ecrit_PSI_Math%C3%A9matiques.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Rapport_Ecrit_PSI_Maths.pdf",
    ),
    ecrit_psi(
        2022,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Sujet_Ecrit_PSI_Modelisation.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Rapport_Ecrit_PSI_mod%C3%A9lisation.pdf",
    ),
    ecrit_psi(
        2022,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Sujet_Ecrit_PSI_Physique.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Rapport_Ecrit_PSI_Physique.pdf",
    ),
    ecrit_psi(
        2022,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Sujet_Ecrit_PSI_SI.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2022_Rapport_Ecrit_PSI_SII.pdf",
    ),
]
