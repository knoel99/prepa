"""Écrits d’informatique de Polytechnique et des ENS, session 2005."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2005,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2005/sujet-2005-ecrit-mp-i_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2005/rapport-2005-mp_ecrit_informatique.pdf",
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
        2005,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2005/sujet-ecrit-2005-i_mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2005/rapport-2005-i_ecrit_mathematiques_informatique.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. La garde identifie aussi la filière PC, groupe I, pour Paris et"
            " Lyon."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        2005,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2005.pdf",
        None,
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. Le sujet porte sur les formes normales disjonctives et les circuits "
            "logiques programmables."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2005,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2005.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Dépouillement "
            "d’élections »."
        ),
    ),
]
