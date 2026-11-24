"""Écrits des concours X et ENS en PSI, session 2025."""

from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2025,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Sujets/2025_PSI_Ep1_Maths_14022025_NB.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Rapports/2025_PSI_RAPPORT_MATHS_Ecrit.pdf",
    ),
    ecrit_psi(
        2025,
        "Modélisation",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Sujets/2025_PSI_Ep8_Modelisation_14022025_NB.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Rapports/2025_PSI_Rapport_Mod%C3%A9lisation_Ecrit.pdf",
    ),
    ecrit_psi(
        2025,
        "Physique PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Sujets/2025_PSI_Ep4_Physique_XSR_14022025_NB.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Rapports/2025_PSI_Rapport_Physique_XSR_Ecrit.pdf",
    ),
    ecrit_psi(
        2025,
        "Physique U",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Sujets/2025_PSI_Ep6_Physique_U_14022025_NB.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Rapports/2025_PSI_Rapport_Physique_Ecrit_V2.pdf",
    ),
    ecrit_psi(
        2025,
        "Sciences industrielles",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Sujets/2025_PSI_Ep3_SI_14022025_Couleur.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2025/Rapports/2025_PSI_Rapport_SI_Ecrit.pdf",
    ),
]
