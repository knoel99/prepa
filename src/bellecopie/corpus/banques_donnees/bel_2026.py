"""BEL, session 2026 : sujets et rapports des oraux B/L et des compositions communes A/L."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_LYON = "https://www.ens-lyon.fr/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques (oral)",
        2026,
        f"{_PSL}/2026.bl_.planches.mathematiques.pdf",
        f"{_PSL}/2026_rapport_oral_mathematiques.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "BL",
        "Économie (oral)",
        2026,
        f"{_PSL}/2026_sujets_economie_tronc_commun.pdf",
        f"{_PSL}/2026_bl_rapport_oral_economie_tronc_commun.pdf",
    ),
    # Chaque rapport de Lyon commence par la composition écrite commune à la BEL.
    EpreuveExterne(
        "BEL",
        "AL",
        "Composition française",
        2026,
        f"{_PSL}/al_commun_francais.pdf",
        f"{_LYON}/2026-11/Composition%20fran%C3%A7aise%20et%20explication%20texte%202026_0.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Philosophie",
        2026,
        f"{_PSL}/al_philo_261107.pdf",
        f"{_LYON}/2026-10/Philosophie%202026.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Histoire contemporaine",
        2026,
        f"{_PSL}/al_commun_hist.pdf",
        f"{_LYON}/2026-10/Histoire%202026.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Géographie",
        2026,
        f"{_LYON}/2026-04/Composition%20de%20g%C3%A9ographie%202026.pdf",
        f"{_LYON}/2026-10/G%C3%A9ographie%202026.pdf",
    ),
]
