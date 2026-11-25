"""Écrits d’informatique de Polytechnique et des ENS, session 2000."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        2000,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2000.pdf",
        None,
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. La composition étudie un tableau d’interrupteurs et l’énumération des "
            "configurations par code de Gray."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique",
        2000,
        "https://www.wikiprepa.fr/concours/data/ens_option-info_mp_2000.pdf",
        None,
        sujet_provenance=(
            "La garde nomme les ENS de Paris, Lyon et Cachan pour la filière MP. Le sujet de"
            " quatre heures étudie les multigraphes orientés et les transducteurs. "
            "Fac-similé publié par WikiPrépa."
        ),
    ),
]
