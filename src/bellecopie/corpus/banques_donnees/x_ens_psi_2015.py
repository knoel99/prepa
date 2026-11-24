"""Écrits des concours X et ENS en PSI, session 2015."""

from ._x_ens_psi import SACLAY, ecrit_psi

EPREUVES = [
    ecrit_psi(
        2015,
        "Maths PSI",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2015_Sujet_1C_PSI_Maths.pdf",
    ),
    # Les trois rapports étiquetés 2017 par Saclay décrivent les sujets 2015 : appareil de
    # rééducation, cuisson par induction et banc d’essai de télescope à deux satellites.
    ecrit_psi(
        2015,
        "Modélisation",
        "https://prepahelp.com/docs/annales/x-ens/psi/prepahelp-x-ens-2015-psi-modelisation-sujet.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2017_RE_1A_PSI_modelisation.pdf",
        provenance="Reproduction du sujet par Prépa Help",
    ),
    ecrit_psi(
        2015,
        "Physique PSI",
        "https://www.alloschool.com/assets/documents/course-252/x-ens-psi-2015-physique-epreuve.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2017_RE_1A_PSI_Physique.pdf",
        provenance="Fac-similé du sujet publié par AlloSchool",
    ),
    ecrit_psi(
        2015,
        "Sciences industrielles",
        "https://prepahelp.com/docs/annales/x-ens/psi/prepahelp-x-ens-2015-psi-si-sujet.pdf",
        f"{SACLAY}/ANNALES_1C/1C_PSI/2017_RE_1A_PSI_SI.pdf",
        provenance="Reproduction du sujet et des documents-réponses par Prépa Help",
    ),
]
