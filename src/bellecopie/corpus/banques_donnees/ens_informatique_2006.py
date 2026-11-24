"""Écrits d’informatique de Polytechnique et des ENS, session 2006."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2006,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2006/sujet-2006-ecrit-mp-i_informatique.pdf",
        None,
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. La garde identifie aussi la filière PC, groupe I, pour Paris et"
            " Lyon."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques-informatique",
        2006,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2006/sujet-ecrit-2006-i_mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2006/rapport-2006-i_ecrit_mathematiques_informatique.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. La garde identifie aussi la filière PC, groupe I, pour Paris et"
            " Lyon."
        ),
    ),
]
