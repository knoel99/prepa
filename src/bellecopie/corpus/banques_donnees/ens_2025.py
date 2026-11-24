"""Mathématiques C et D des ENS, session 2025, filières MP et MPI."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    # L’index MP/MPI lie le rapport C mais ne donne pas le PDF du sujet. VMaths
    # publie une transcription de dix pages ; le rapport confirme les questions.
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2025,
        "https://www.vmaths.fr/wp-content/uploads/XENS/MP/X_ENS_2025_MP_MC_enonce.pdf",
        f"{_BANQUE}/2025/11/Rapport_ECRIT_Maths_C_2025.pdf",
        sujet_provenance="Transcription du sujet publiée par VMaths",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2025,
        f"{_PSL}/2025.mathsd.pdf",
        f"{_BANQUE}/2025/11/Rapport_ECRIT_Maths_D_2025.pdf",
    ),
]
