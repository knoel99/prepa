"""Sujets et rapports officiels du lot examens scolaires, session 2024."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "BMA",
        "Toutes spécialités",
        "Histoire-géographie et enseignement moral et civique",
        2024,
        "https://www.education.gouv.fr/sites/default/files/document/"
        "Baccalaur%C3%A9at%20professionnel%202024%20-%20BMA%20%3A%20Histoire-G%C3%A9ograp"
        "hie%20-%20EMC-402231.pdf",
        lien_seulement=True,
    ),
]
