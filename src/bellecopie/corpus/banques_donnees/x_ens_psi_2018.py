"""Écrits des concours X et ENS en PSI, session 2018."""

from ._x_ens_psi import SACLAY, ULM, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2018,
        "Maths PSI",
        f"{ULM}/2018_psi_sujet_math.pdf",
    ),
    ecrit_psi(
        2018,
        "Modélisation",
        f"{ULM}/2018_psi_sujet_modelisation.pdf",
    ),
    ecrit_psi(
        2018,
        "Physique PSI",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/enonces.pdf/2018/PSI_PHYSIQUE_X_1_2018.enonce.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2018_Rapports_Ecrits_PSI_Physique_0.pdf",
        provenance="Sujet reproduit par Doc-Solus",
    ),
    ecrit_psi(
        2018,
        "Physique U",
        f"{ULM}/2018_psi_sujet_phyu.pdf",
        f"{ULM}/18_psi_rap_ephyu.pdf",
    ),
    ecrit_psi(
        2018,
        "Sciences industrielles",
        "https://prepahelp.com/docs/annales/x-ens/psi/prepahelp-x-ens-2018-psi-si-sujet.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2018_Rapports_Ecrit_PSI_SI.pdf",
        provenance="Reproduction du sujet et des documents-réponses par Prépa Help",
    ),
]
