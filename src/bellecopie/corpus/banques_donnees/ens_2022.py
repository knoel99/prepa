"""Mathématiques C (inter-ENS) et D (Ulm), session 2022, filière MP."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_BANQUE = "https://banques-ecoles.fr/cms/wp-content/uploads"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2022,
        f"{_BANQUE}/2022/09/22_mp_sujet_MathC.pdf",
        f"{_PSL}/22_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2022,
        f"{_PSL}/22_mp_sujet_mathd.pdf",
        f"{_PSL}/22_mp_rap_emathd.pdf",
    ),
]
