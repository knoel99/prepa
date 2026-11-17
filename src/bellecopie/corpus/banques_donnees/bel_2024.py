"""BEL (voie B/L), session 2024 : composition de sciences sociales, sujet et rapport."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Sciences sociales",
        2024,
        f"{_PSL}/2024_blses_sujet_composition_sciences_sociales.pdf",
        f"{_PSL}/2024_bl_rapport_ecrit_sciences_economiques_et_sociales.pdf",
    ),
]
