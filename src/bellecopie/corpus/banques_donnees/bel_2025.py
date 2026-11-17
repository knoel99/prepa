"""BEL (Banque d'épreuves littéraires des ENS), session 2025 : voies B/L et A/L."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne("BEL", "BL", matiere, 2025, f"{_PSL}/{sujet}.pdf", f"{_PSL}/{rapport}.pdf")
    for matiere, sujet, rapport in (
        (
            "Composition française",
            "2025_blses_sujet_composition_francaise",
            "2025_bl_rapport_ecrit_francais",
        ),
        ("Philosophie", "2025_blses_sujet_philosophie", "2025_bl_rapport_ecrit_philosophie"),
        (
            "Histoire contemporaine",
            "2025_blses_sujet_composition_histoire",
            "2025_bl_rapport_ecrit_histoire",
        ),
        ("Mathématiques (oral)", "planches2025", "2025_bl_rapport_oral_mathematiques"),
    )
] + [
    # Rapport écrit publié sur la page mais en 404 (relevé du 2026-11-17) : sujet seul.
    EpreuveExterne(
        "BEL",
        "BL",
        "Sciences sociales",
        2025,
        f"{_PSL}/2025_blses_sujet_composition_sciences_sociales.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Composition française",
        2025,
        f"{_PSL}/2025_al_tronc_commun_francais.pdf",
        f"{_PSL}/2025_bel_rapport_ecrit_composition_francaise.pdf",
    ),
]
