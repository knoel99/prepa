"""Écrits des concours X et ENS en PSI, session 2021."""

from ._x_ens_psi import SACLAY, ULM, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2021,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Sujet_1A_PSI_Maths.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Rapport_Ecrit_PSI_Maths.pdf",
    ),
    ecrit_psi(
        2021,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Sujet_1A_PSI_Modelisation.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Rapport_Ecrit_PSI_Modelisation.pdf",
    ),
    ecrit_psi(
        2021,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Sujet_1A_PSI_Phy_XCR.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_rapport_ecrits_PSI_physique.pdf",
    ),
    ecrit_psi(
        2021,
        "Physique U",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Sujet_1A_PSI_PhyU.pdf",
        f"{ULM}/rapport_physique_psi_20213.pdf",
    ),
    ecrit_psi(
        2021,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Sujet_1A_PSI_ScIndus_v2.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2021_Rapport_ecrit_PSI_SI.pdf",
    ),
]
