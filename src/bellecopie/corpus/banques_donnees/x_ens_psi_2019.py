"""Écrits des concours X et ENS en PSI, session 2019."""

from ._x_ens_psi import SACLAY, ULM, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2019,
        "Maths PSI",
        f"{ULM}/19_psi_math_sujet.pdf",
    ),
    ecrit_psi(
        2019,
        "Modélisation",
        f"{ULM}/19_psi_mod_sujet.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2019_Rapport_Ecrits_PSI_Modelisation.pdf",
    ),
    ecrit_psi(
        2019,
        "Physique PSI",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2019/PSI_PHYSIQUE_X_1_2019.enonce.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2019_Rapport_Ecrits_PSI_Physique.pdf",
        provenance="Sujet reproduit par Doc-Solus",
    ),
    ecrit_psi(
        2019,
        "Physique U",
        f"{ULM}/19_psi_phyu_sujet.pdf",
    ),
    ecrit_psi(
        2019,
        "Sciences industrielles",
        "https://prepahelp.com/docs/annales/x-ens/psi/prepahelp-x-ens-2019-psi-si-sujet.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2019_Rapport_Ecrits_PSI_SI.pdf",
        provenance="Reproduction du sujet et des documents-réponses par Prépa Help",
    ),
]
