"""BEL, session 2024 : épreuves écrites des voies A/L et B/L."""

from ..banques import EpreuveExterne
from ._bel_langues_al import ecrits_de_langues
from ._bel_specialites_al import ecrits_de_specialite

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

EPREUVES += [
    EpreuveExterne(
        "BEL", "BL", matiere, 2024, f"{_PSL}/{sujet}", f"{_PSL}/{rapport}" if rapport else None
    )
    for matiere, sujet, rapport in (
        (
            "Allemand",
            "2024_blses_sujet_analyse_commentaire_allemand.pdf",
            "2024_bl_rapport_ecrit_allemand.pdf",
        ),
        (
            "Anglais",
            "2024_blses_sujet_analyse_commentaire_anglais.pdf",
            "2024_bl_rapport_ecrit_anglais.pdf",
        ),
        ("Arabe", "2024_blses_sujet_analyse_commentaire_arabe.pdf", None),
        (
            "Chinois",
            "2024_blses_sujet_analyse_commentaire_chinois.pdf",
            "2024_bl_rapport_ecrit_chinois.pdf",
        ),
        (
            "Composition française",
            "2024_blses_sujet_composition_francaise.pdf",
            "2024_bl_rapport_ecrit_francais.pdf",
        ),
        (
            "Espagnol",
            "2024_blses_sujet_analyse_commentaire_espagnol.pdf",
            "2024_bl_rapport_ecrit_espagnol_epreuve_a_option.pdf",
        ),
        (
            "Géographie",
            "2024_blses_sujet_composition_geographie.pdf",
            "2024_bl_rapport_ecrit_geographie_epreuve_a_option.pdf",
        ),
        (
            "Histoire contemporaine",
            "2024_blses_sujet_composition_histoire.pdf",
            "2024_bl_rapport_ecrit_histoire.pdf",
        ),
        (
            "Italien",
            "2024_blses_sujet_analyse_commentaire_italien.pdf",
            "2024_bl_rapport_ecrit_italien.pdf",
        ),
        (
            "Philosophie",
            "2024_blses_sujet_composition_philosophie.pdf",
            "2024_bl_rapport_ecrit_philosophie.pdf",
        ),
        (
            "Russe",
            "2024_blses_sujet_analyse_commentaire_russe.pdf",
            "2024_bl_rapport_ecrit_russe.pdf",
        ),
        (
            "Version grecque",
            "2024_blses_sujet_version_grecque.pdf",
            "2024_bl_rapport_ecrit_grec_ancien.pdf",
        ),
        (
            "Version latine",
            "2024_blses_sujet_version_latine.pdf",
            "2024_bl_rapport_ecrit_latin.pdf",
        ),
    )
]

# Le rapport écrit de mathématiques déposé à l’ENS est en 404. L’APML conserve le
# rapport signé par Nina Aguillon, Jérémie Bettinelli et Igor Kortchemski.
EPREUVES.append(
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques",
        2024,
        f"{_PSL}/2024_blses_sujet_composition_mathematiques.pdf",
        "https://apml-maths.com/wp-content/uploads/2024/09/2024_bl_rapport_ecrit_mathematiques.pdf",
    )
)

EPREUVES.extend(
    ecrits_de_langues(
        2024,
        "2024-11/Commentaire%20d%27un%20texte%20en%20LVE%20et%20traduction.pdf",
        "2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf",
        [
            ("Allemand", 2, "2024-11/Allemand%202024%20OK.pdf", 10, 16),
            ("Anglais", 4, "2024-11/Anglais%202024%20OK.pdf", 11, 29),
            ("Arabe", 6, "2024-11/Arabe%202024%20OK.pdf", 12, 4),
            ("Chinois", 8, "2024-11/Chinois%202024%20OK.pdf", 13, 5),
            ("Espagnol", 10, "2024-11/Espagnol%202024%20OK.pdf", 14, 15),
            ("Italien", 12, "2024-11/Italien%202024%20OK.pdf", 15, 9),
            ("Japonais", 14, "2024-11/Japonais%202024%20OK.pdf", None, None),
            ("Polonais", 16, "2024-11/Polonais%202024%20OK.pdf", 16, 6),
            ("Portugais", 18, "2024-11/Portugais%202024%20OK.pdf", None, None),
            ("Russe", 20, "2024-11/Russe%202024%20OK.pdf", 17, 12),
        ],
    )
)

EPREUVES.extend(
    ecrits_de_specialite(
        2024,
        "2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf",
        [
            (
                "Deuxième composition de philosophie (Lyon)",
                2,
                "2024-11/Philosophie%202024%20OK.pdf#page=11",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
            (
                "Version grecque (Lyon)",
                4,
                "2024-11/Grec%202024%20OK.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Version latine (Lyon)",
                3,
                "2024-11/Latin%202024.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Étude de texte français (Lyon)",
                6,
                "2024-11/Lettres%20Modernes%202024.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Explication de documents historiques (Lyon)",
                8,
                "2024-11/Histoire%202024%20OK.pdf#page=22",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
        ],
    )
)
