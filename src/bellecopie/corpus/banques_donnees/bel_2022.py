"""BEL (voie B/L), session 2022 : composition de mathématiques, sujet et rapport en ligne."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques",
        2022,
        f"{_PSL}/bl_22_mathematiques.pdf",
        f"{_PSL}/2022_bl_rapport_ecrit_mathematiques.pdf",
    ),
]
