"""Mathématiques C (inter-ENS) et D (Ulm), session 2023, filières MP et MPI."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2023,
        f"{_BANQUE}/2023/10/23_mp_sujet_MathC.pdf",
        f"{_PSL}/23_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2023,
        f"{_BANQUE}/2023/09/23_mp_sujet_MathD.pdf",
        f"{_PSL}/23_mp_rap_emathd.pdf",
    ),
]
