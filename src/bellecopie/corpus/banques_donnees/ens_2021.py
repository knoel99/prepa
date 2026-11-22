"""ENS MP, session 2021 : mathématiques C (inter-ENS) et D (Ulm)."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2021,
        f"{_PSL}/2021_mp_sujet_mathc.pdf",
        f"{_PSL}/21_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2021,
        f"{_PSL}/21_mp_sujet_mathd.pdf",
        f"{_PSL}/21_mp_rap_emathd.pdf",
    ),
]
