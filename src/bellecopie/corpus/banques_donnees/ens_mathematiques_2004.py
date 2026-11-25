"""Écrits de mathématiques des ENS, session 2004."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques Paris-Cachan",
        2004,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2004/sujet-2004-ecrit-mp_mathematiques_cachan_paris.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2004/rapport-2004-mp_ecrit_mathematiques_cachan_paris.pdf",
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris et Cachan, en filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques Paris-Lyon",
        2004,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2004/sujet-2004-ecrit-mp_mathematiques_lyon_paris.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2004/rapport-2004-mp_ecrit_mathematiques_lyon_paris.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris et Lyon, en filière MP."
        ),
    ),
]
