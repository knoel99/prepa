"""Compositions d’informatique et de mathématiques-informatique des ENS, session 1999."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Ulm-Lyon",
        "Informatique",
        1999,
        "https://stephane.gonnord.org/Info/ul99.pdf",
        None,
        sujet_provenance=(
            "Le cahier LUC 321 est commun à Ulm et Lyon. Cette épreuve de quatre heures étudie "
            "les automates cellulaires, leur réversibilité et les graphes de de Bruijn. La "
            "garde ne précise pas les groupes."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Groupes M, I et MP",
        "Mathématiques-informatique",
        1999,
        "https://stephane.gonnord.org/Info/lc99.pdf",
        None,
        sujet_provenance=(
            "Le cahier LCC 551 est commun à Lyon et Cachan, groupes M, I et MP. Cette "
            "composition de trois heures porte sur la représentation creuse des polynômes, "
            "leurs racines et leur signe."
        ),
    ),
]
