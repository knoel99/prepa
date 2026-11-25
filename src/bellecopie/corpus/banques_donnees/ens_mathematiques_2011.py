"""Écrits de mathématiques des ENS, session 2011."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths C",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2011/2011%20Math_MP_C.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2011/rap_ecrit_maths_c_ulc_mp2011.pdf",
        sujet_provenance=(
            "La garde porte la mention ULC. L’épreuve de quatre heures est commune à Ulm, "
            "Lyon et Cachan."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Maths D",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2011/sujet_math_d_mp2011.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2011/rap_ecrit_math_d_u_mp2011.pdf",
        sujet_provenance=(
            "Composition de mathématiques D de six heures propre à l’ENS de la rue d’Ulm, "
            "en filière MP."
        ),
    ),
]
