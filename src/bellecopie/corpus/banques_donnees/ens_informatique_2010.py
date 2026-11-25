"""Écrits d’informatique de Polytechnique et des ENS, session 2010."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique",
        2010,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2010/INFORMATIQUE%2010.04M.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/session-2010/Rapport_ecrit_%20info.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. Les 30 questions étudient des programmes à compteurs entiers et"
            " les systèmes à addition de vecteurs avec états."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques-informatique",
        2010,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2010/MATHEMATIQUES%20-%20INFORMATIQUE%2010.05M.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2010/Rapport_math-info.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        2010,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2010.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2010/MP_INFO_X_1_2010.rapport.pdf",
        sujet_provenance=(
            "Fac-similé de la composition propre à l’École polytechnique, en MP option "
            "informatique. Le sujet et le rapport des correcteurs portent sur le plus proche"
            " ancêtre commun."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2010,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2010.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Rechercher un mot "
            "dans un texte et compter ses occurrences »."
        ),
    ),
]
