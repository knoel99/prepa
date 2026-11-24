"""Mathématiques C (inter-ENS) et D (Ulm), session 2018, filière MP."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2018,
        f"{_PSL}/2018_mpi_sujet_mathc.pdf",
        f"{_PSL}/18_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2018,
        f"{_BANQUE}/2018/05/2018_MPI_sujet_MathD.pdf",
        f"{_PSL}/18_mp_rap_emathd.pdf",
    ),
]
