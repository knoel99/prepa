"""ENS MP, session 2020 : mathématiques C (inter-ENS) et D (Ulm)."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2020,
        f"{_PSL}/20_mp_mathc_sujet.pdf",
        f"{_PSL}/20_mp_rap_emathc.pdf",
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2020,
        f"{_PSL}/20_mp_mathd_sujet.pdf",
        f"{_PSL}/20_mp_rap_emathd.pdf",
    ),
]
