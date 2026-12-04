"""BEL (Banque d'épreuves littéraires des ENS), session 2025 : voies B/L et A/L."""

from ..banques import EpreuveExterne
from ._bel_langues_al import ecrits_de_langues
from ._bel_specialites_al import ecrits_de_specialite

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

# Épreuves B/L identifiées individuellement sur la page officielle d’Ulm.
EPREUVES += [
    EpreuveExterne(
        "BEL", "BL", matiere, 2025, f"{_PSL}/{sujet}", f"{_PSL}/{rapport}" if rapport else None
    )
    for matiere, sujet, rapport in (
        (
            "Version latine",
            "2025_blses_epreuve_a_option_sujet_version_latine.pdf",
            "2025_bl_rapport_ecrit_latin.pdf",
        ),
        (
            "Version grecque",
            "2025_blses_sujet_version_grecque.pdf",
            "2025_bl_grec_ancien_ecrit_et_oral_option.pdf",
        ),
        (
            "Géographie",
            "2025_blses_epreuve_a_option_sujet_geographie.pdf",
            "2025_bl_rapport_ecrit_geographie_option.pdf",
        ),
        (
            "Allemand",
            "2025_blses_epreuve_a_option_sujet_allemand.pdf",
            "2025_bl_rapport_ecrit_allemand_option.pdf",
        ),
        (
            "Allemand (oral, tronc commun)",
            "sujets_allemand_oral_tc.pdf",
            "2025_bl_rapport_oral_allemand_tc.pdf",
        ),
        (
            "Allemand (oral, option)",
            "sujets_allemand_oral_option.pdf",
            "2025_bl_rapport_oral_allemandl_option.pdf",
        ),
        (
            "Anglais",
            "2025_blses_epreuve_a_option_sujet_anglais.pdf",
            "2025_bl_rapport_ecrit_anglais_option.pdf",
        ),
        ("Arabe", "2025_blses_epreuve_a_option_sujet_arabe.pdf", None),
        (
            "Chinois",
            "2025_blses_epreuve_a_option_sujet_chinois.pdf",
            "2025_bl_rapport_ecrit_chinois_option.pdf",
        ),
        (
            "Espagnol",
            "2025_blses_epreuve_a_option_sujet_espagnol.pdf",
            "2025_bl_rapport_espagnol_ecrit_option.pdf",
        ),
        ("Hébreu", "2025_blses_epreuve_a_option_sujet_hebreu.pdf", None),
        (
            "Italien",
            "2025_blses_epreuve_a_option_sujet_italien.pdf",
            "2025_bl_rapport_ecrit_italien_option.pdf",
        ),
        (
            "Russe",
            "2025_blses_epreuve_a_option_sujet_russe.pdf",
            "2025_bl_rapport_russe_ecrit_option.pdf",
        ),
    )
] + [
    # Le lien de rapport de l’ENS est en 404. L’APML diffuse le document signé du jury.
    EpreuveExterne(
        "BEL",
        "BL",
        "Mathématiques",
        2025,
        f"{_PSL}/2025_blses_sujet_mathematiques.pdf",
        "https://apml-maths.com/wp-content/uploads/2025/11/2025_bl_rapport_ecrit_mathematiques.pdf",
    ),
]

EPREUVES.extend(
    ecrits_de_langues(
        2025,
        "2025-07/Commentaire%20et%20traduction.pdf",
        "2025-09/251113.pdf",
        [
            ("Allemand", 2, "2025-11/Allemand%202025%20OK%20Lyon%20RELU.pdf", 10, 17),
            ("Anglais", 4, "2025-11/Anglais%202025%20RELU.pdf", 11, 23),
            ("Arabe", 6, "2025-11/Arabe%202025%20OK%20Lyon%20RELU.pdf", 12, 4),
            ("Chinois", 8, "2025-11/Chinois%202025%20OK%20Lyon%20RELU.pdf", 13, 5),
            ("Espagnol", 10, "2025-11/Espagnol%202025%20OK%20Lyon%20RELU.pdf", 14, 12),
            ("Italien", 12, "2025-11/Italien%202025%20OK%20Lyon%20RELU%20CMCM%20FIN.pdf", 15, 7),
            ("Japonais", 14, "2025-11/Japonais%202025%20OK%20Lyon%20RELU.pdf", None, None),
            ("Polonais", 16, "2025-11/Polonais%202025%20OK%20Lyon%20RELU.pdf", 16, 13),
            ("Portugais", 18, "2025-11/Portugais%202025%20OK%20Lyon%20RELU.pdf", None, None),
            ("Russe", 20, "2025-11/Russe%202025%20OK%20Lyon%20RELU.pdf", 17, 13),
        ],
    )
)

EPREUVES.extend(
    ecrits_de_specialite(
        2025,
        "2025-09/251113.pdf",
        [
            (
                "Deuxième composition de philosophie (Lyon)",
                3,
                "2025-11/Philosophie%202025%20OK%20Lyon%20RELU.pdf#page=11",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
            (
                "Version grecque (Lyon)",
                5,
                "2025-11/Grec%202025%20relu%20IM.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Version latine (Lyon)",
                4,
                "2025-11/Latin%202025%20relu%20IM.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Étude de texte français (Lyon)",
                6,
                "2025-11/Lettres%20Modernes%202025%20relu%20IM.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Explication de documents historiques (Lyon)",
                8,
                "2025-11/Histoire%202025%20OK%20Lyon%20RELU.pdf#page=7",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
        ],
    )
)
