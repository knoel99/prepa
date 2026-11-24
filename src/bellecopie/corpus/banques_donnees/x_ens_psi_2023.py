"""Écrits des concours X et ENS en PSI, session 2023."""

from ._x_ens_psi import SACLAY, ULM, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2023,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_MATHS_PSI_001.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_PSI_rapport_ecrit_Maths.pdf",
    ),
    ecrit_psi(
        2023,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_MODELISATION_PSI_001.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_PSI_rapport_ecrit_Modelisation.pdf",
    ),
    ecrit_psi(
        2023,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_PHYSIQUE_PSI_001.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_PSI_rapport_ecrit_Physique.pdf",
    ),
    ecrit_psi(
        2023,
        "Physique U",
        "https://cpge-paradise.com/Concours2023/X/PhysiqueUPSI2023.pdf",
        f"{ULM}/2023_psi_rapport_ecrit_physique_ulm.pdf",
        provenance="Fac-similé du sujet publié par CPGE Paradise",
    ),
    ecrit_psi(
        2023,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_Sujet_ecrit_SI_PSI.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2023_PSI_rapport_ecrit_SI.pdf",
    ),
]
