"""Épreuves de la Banque d’épreuves littéraires, session 2023."""

from ._bel_langues_al import ecrits_de_langues
from ._bel_specialites_al import ecrits_de_specialite

EPREUVES = ecrits_de_langues(
    2023,
    "2023-09/Commentaire-d-un-texte-en-LVE.pdf",
    "2023-09/Epreuve-de-specialite.pdf",
    [
        ("Allemand", 2, "2023-11/Allemand-2023.pdf", 10, 16),
        ("Anglais", 4, "2023-11/Anglais-2023.pdf", 11, 23),
        ("Arabe", 6, "2023-12/Arabe-2023.pdf", None, None),
        ("Chinois", 8, "2023-11/Chinois-2023.pdf", 12, 5),
        ("Espagnol", 10, "2023-11/Espagnol-2023.pdf", 13, 13),
        ("Grec moderne", 12, "2023-12/Grec-moderne-2023-V2.pdf", None, None),
        ("Italien", 14, "2023-11/Italien-2023.pdf", 14, 7),
        ("Japonais", 16, "2023-12/Japonais-2023-V2.pdf", None, None),
        ("Polonais", 18, "2023-11/Polonais-2023.pdf", 15, None),
        ("Portugais", 20, "2023-11/Portugais-2023.pdf", 16, 7),
        ("Russe", 22, "2023-11/Russe-2023.pdf", 17, 11),
    ],
)

EPREUVES.extend(
    ecrits_de_specialite(
        2023,
        "2023-09/Epreuve-de-specialite.pdf",
        [
            (
                "Deuxième composition de philosophie (Lyon)",
                3,
                "2023-11/Philosophie-2023.pdf#page=9",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
            (
                "Version grecque (Lyon)",
                4,
                "2023-11/Grec-2023.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts. "
                "Le sujet porte 3 heures. Le rapport grec, page 2, précise le passage "
                "à 4 heures en 2023.",
            ),
            (
                "Version latine (Lyon)",
                5,
                "2023-11/Latin-2023.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Étude de texte français (Lyon)",
                6,
                "2023-11/Lettres-Modernes-2023.pdf#page=2",
                "Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts.",
            ),
            (
                "Explication de documents historiques (Lyon)",
                8,
                "2023-11/Histoire-2023.pdf#page=20",
                "Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines.",
            ),
        ],
    )
)
