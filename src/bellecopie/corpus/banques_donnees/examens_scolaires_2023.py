"""Sujets et rapports officiels du lot examens scolaires, session 2023."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "CFG",
        "Candidats individuels",
        "Mathématiques",
        2023,
        "https://pedagogie.ac-strasbourg.fr/fileadmin/pedagogie/mathematiques/College/"
        "Examen/CFG/Sujet_CFG_maths_novembre_2023.pdf",
        lien_seulement=True,
    ),
]
