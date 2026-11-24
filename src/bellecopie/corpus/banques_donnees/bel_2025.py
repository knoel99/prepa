"""BEL (Banque d'épreuves littéraires des ENS), session 2025 : voies B/L et A/L."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files"
_LYON = "https://www.ens-lyon.fr/sites/default/files/2025-11"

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
    EpreuveExterne(
        "BEL",
        "AL",
        "Philosophie",
        2025,
        f"{_PSL}/2025_al_tronc_commun_philosophie.pdf",
        f"{_LYON}/Philosophie%202025%20OK%20Lyon%20RELU.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Histoire contemporaine",
        2025,
        f"{_PSL}/2025_al_tronc_commun_histoire.pdf",
        f"{_LYON}/Histoire%202025%20OK%20Lyon%20RELU.pdf",
    ),
    EpreuveExterne(
        "BEL",
        "AL",
        "Géographie",
        2025,
        "https://www.ens-lyon.fr/sites/default/files/2025-07/Composition%20de%20g%C3%A9ographie.pdf",
        f"{_LYON}/G%C3%A9ographie%202025%20RELU.pdf",
    ),
]
