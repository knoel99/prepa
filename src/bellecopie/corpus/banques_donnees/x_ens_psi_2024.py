"""Écrits des concours X et ENS en PSI, session 2024."""

from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2024,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_PSI_Maths_XUSR.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_Rapport_PSI_Maths_ECRIT.pdf",
    ),
    ecrit_psi(
        2024,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_PSI_Mod%C3%A9lisation_XUSR.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_Rapport_%C3%A9crit_mod%C3%A9lisation.pdf",
    ),
    ecrit_psi(
        2024,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_PSI_Physique_XSR.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_Rapport_PSI_Physique_ECRIT.pdf",
    ),
    # L’index d’Ulm renvoie au rapport 2023. La garde du fac-similé porte le 18 avril 2024.
    ecrit_psi(
        2024,
        "Physique U",
        "https://cpge-paradise.com/Concours2024/XENS/PSI/PhysUPSI2024bis.pdf",
        provenance="Fac-similé du sujet publié par CPGE Paradise",
    ),
    ecrit_psi(
        2024,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_PSI_Sciences_Industrielles_XSR.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2024_Rapport_ecrit_SII.pdf",
    ),
]
