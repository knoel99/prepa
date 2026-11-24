"""BEL, session 2024 : compositions écrites des voies A/L et B/L."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files/2024-11"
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
] + [
    EpreuveExterne("BEL", "AL", matiere, 2024, f"{_LYON}/{sujet}.pdf", f"{_LYON}/{rapport}.pdf")
    for matiere, sujet, rapport in (
        (
            "Composition française",
            "Composition%20fran%C3%A7aise",
            "Composition%20fran%C3%A7aise%20et%20explication%20texte%202024%20OK",
        ),
        ("Philosophie", "Composition%20de%20philosophie", "Philosophie%202024%20OK"),
        ("Géographie", "Composition%20de%20g%C3%A9ographie", "G%C3%A9ographie%202024_0"),
        ("Histoire contemporaine", "Composition%20d%27histoire", "Histoire%202024%20OK"),
    )
]
