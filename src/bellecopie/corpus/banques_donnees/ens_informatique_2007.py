"""Écrits d’informatique de Polytechnique et des ENS, session 2007."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2007,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2007/sujet-2007-ecrit-mp-informatique.pdf",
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
        2007,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2007/sujet-ecrit-2007-i-mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2007/rapport-2007-i_ecrit_mathematiques_informatique.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. La garde identifie aussi la filière PC, groupe I, pour Paris et"
            " Lyon."
        ),
    ),
]
