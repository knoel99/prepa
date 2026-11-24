"""Sujets d’oral de la sélection internationale Lettres de l’ENS-PSL en 2026."""

from ..banques import EpreuveExterne

_PDF = "https://www.ens.psl.eu/sites/default/files"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Histoire (oral 1)",
        2026,
        f"{_PDF}/sujet_oral_1.pdf",
        f"{_PDF}/rapport_jury_sil_-_histoire_2026.pdf",
        sujet_provenance=(
            "Jean Delage, « L’émigration russe à Paris », L’Écho de Paris, 13 novembre 1929."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Histoire (oral 2)",
        2026,
        f"{_PDF}/sujet_oral_2.pdf",
        f"{_PDF}/rapport_jury_sil_-_histoire_2026.pdf",
        sujet_provenance=(
            "Extraits de rapports du ministère français des Affaires étrangères sur "
            "l’Espagne et l’Europe."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Histoire (oral 3)",
        2026,
        f"{_PDF}/sujet_oral_3.pdf",
        f"{_PDF}/rapport_jury_sil_-_histoire_2026.pdf",
        sujet_provenance=(
            "L’authentique Habita de Frédéric Barberousse, document accompagné de sa présentation."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Études cognitives (oral)",
        2026,
        f"{_PDF}/cogsci_sujet-oral-sil-2026-1.pdf",
        f"{_PDF}/rapport_etudes_cognitives_sil_2026.pdf",
        sujet_provenance=(
            "Six questions sur l’article de Herman Cappelen et Josh Dever relatif à "
            "l’introspection des modèles de langage. Le document reproduit les six questions "
            "en français et en anglais."
        ),
    ),
]
