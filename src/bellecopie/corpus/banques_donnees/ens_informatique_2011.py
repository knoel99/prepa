"""Écrits d’informatique de Polytechnique et des ENS, session 2011."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique-mathématiques",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2011/2011%20Info_Maths.pdf",
        None,
        sujet_provenance=(
            "Composition de quatre heures du concours informatique des ENS, en filière MP."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Informatique B",
        2011,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2011/info_b_mppc2011.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-pc/rapports-des-jurys-de-la-banque-pc/session-2011/rap_ecrit_info_b_xc_pc2011.pdf",
        sujet_provenance=(
            "La garde indique MP hors spécialité informatique et PC. La composition dure "
            "deux heures. L’original sur les permutations est conservé dans la rubrique MP. "
            "Le sujet indiqué dans la rubrique PC renvoie au rapport de 2014."
        ),
    ),
]
