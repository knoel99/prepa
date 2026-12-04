"""Écrits de mathématiques des ENS, session 2006."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques MPI 1",
        2006,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2006/sujet-2006-ecrit-mp_mathematiques_1.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2006/rapport-2006-mp_ecrit_mathematique_1.pdf",
        sujet_provenance=(
            "Composition de six heures commune aux ENS de Paris, Lyon et Cachan, en filière MP."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques MPI 2",
        2006,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2006/sujet-2006-ecrit-mp_mathematiques_2.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2006/rapport-2006-mp_ecrit_mathematiques_2.pdf",
        sujet_provenance=(
            "Composition de quatre heures commune aux ENS de Paris, Lyon et Cachan pour "
            "les groupes MP/MPI et I de la filière MP. La garde indique également une "
            "option commune à Paris et Lyon pour le groupe I des filières MP et PC. "
            "Cahier original publié par la banque."
        ),
    ),
]
