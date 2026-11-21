"""Sujets et rapports officiels du lot examens scolaires, session 2026."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Bac général",
        "Terminale",
        "Humanités, littérature et philosophie",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-general-2026-humanites-litterature-et-philosophie-517715.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "Bac technologique",
        "Toutes séries",
        "Philosophie",
        2026,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "baccalaureat-technologique-2026-philosophie-517490.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BTS maritime",
        "Toutes spécialités",
        "Culture maritime et expression française",
        2026,
        "https://formations.mer.gouv.fr/sites/default/files/2026-07/0707BTSCMFR_couleur.pdf",
        lien_seulement=True,
    ),
    EpreuveExterne(
        "BT",
        "Métiers de la musique",
        "Français",
        2026,
        "https://pedagogie.ac-lille.fr/lettres/wp-content/uploads/sites/36/2024/11/"
        "BT-2026-SUJET.pdf",
        lien_seulement=True,
    ),
]
