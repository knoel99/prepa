"""Mathématiques C (inter-ENS) et D (Ulm), session 2019, filière MP."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2019,
        f"{_PSL}/19_mpi_mathc_sujet.pdf",
        f"{_BANQUE}/2019/10/19_MP_rap_eMathC.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2019,
        f"{_PSL}/19_mpi_mathd_sujet.pdf",
        f"{_PSL}/19_mp_rap_emathd_u.pdf",
    ),
]
