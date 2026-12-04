"""Écrits des concours X et ENS en PSI, session 2020."""

from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2020,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Sujet_1A_PSI_Maths.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Rapport_Ecrit_PSI_Maths.pdf",
    ),
    ecrit_psi(
        2020,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Sujet_1A_PSI_Modelisation.pdf",
    ),
    ecrit_psi(
        2020,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Sujet_1A_PSI_Physique.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_RAPPORT_ECRIT_PSI_PHYSIQUE_XCR.pdf",
    ),
    ecrit_psi(
        2020,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Sujet_1A_PSI_ScIndus.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2020/2020_Rapport_Ecrit_PSI_SI.pdf",
    ),
]
