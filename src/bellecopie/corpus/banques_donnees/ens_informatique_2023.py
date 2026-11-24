"""Écrits d’informatique de Polytechnique et des ENS, session 2023."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-MPI",
        "Informatique fondamentale",
        2023,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2023/12/23_mp_sujet_InfoFond.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2023/11/23_mp_rap_eInfoFond.pdf",
        sujet_provenance=(
            "Composition d’informatique fondamentale de quatre heures, commune aux filières "
            "MP et MPI des quatre ENS."
        ),
    ),
]
