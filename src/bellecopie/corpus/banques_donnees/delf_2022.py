"""Production écrite DELF A1 tout public du sujet de démonstration édité en 2022."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "DELF",
        "A1 tout public",
        "Production écrite",
        2022,
        "https://www.france-education-international.fr/document/delf-dalf-a1-tp-candidat-coll-sujet-demo",
        lien_seulement=True,
    ),
]
