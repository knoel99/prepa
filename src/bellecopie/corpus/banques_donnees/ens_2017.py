"""Mathématiques C (inter-ENS) et D (Ulm), session 2017, filière MP."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2017,
        f"{_BANQUE}/2017/07/2017_MP_sujet_MathC.pdf",
        f"{_PSL}/17_MP_rap_eMathC.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2017,
        f"{_PSL}/2017_MP_sujet_mathD.pdf",
        f"{_PSL}/17_MP_rap_eMathD.pdf",
    ),
]
