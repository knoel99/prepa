"""BEL, session 2026 : oraux B/L de mathématiques et d'économie (sujets + rapports) ; sujets A/L."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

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
    # A/L : sujets seuls, les rapports écrits 2026 ne sont pas parus.
    EpreuveExterne("BEL", "AL", "Composition française", 2026, f"{_PSL}/al_commun_francais.pdf"),
    EpreuveExterne("BEL", "AL", "Philosophie", 2026, f"{_PSL}/al_philo_261107.pdf"),
    EpreuveExterne("BEL", "AL", "Histoire contemporaine", 2026, f"{_PSL}/al_commun_hist.pdf"),
]
