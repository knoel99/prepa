"""Écrits d’informatique de Polytechnique et des ENS, session 2001."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        2001,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2001.pdf",
        None,
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. La composition relie des flots sur des arbres binaires à la triangulation "
            "de polygones et à la coloration."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique",
        2001,
        "https://www.wikiprepa.fr/concours/data/ens_info_mp_2001.pdf",
        None,
        sujet_provenance=(
            "La garde nomme les ENS de Paris, Lyon et Cachan pour la filière MP. Le sujet de"
            " quatre heures étudie les morphismes de mots et les L-systèmes. Fac-similé "
            "publié par WikiPrépa."
        ),
    ),
]
