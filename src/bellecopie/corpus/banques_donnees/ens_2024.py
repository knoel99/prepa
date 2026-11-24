"""Mathématiques C (inter-ENS) et D (Ulm), session 2024, filières MP et MPI."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Maths C",
        2024,
        f"{_PSL}/24_mp_sujet_mathc.pdf",
        f"{_PSL}/24_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2024,
        f"{_PSL}/24_mp_sujet_mathd.pdf",
        f"{_PSL}/24_mp_rap_emathd.pdf",
    ),
]
