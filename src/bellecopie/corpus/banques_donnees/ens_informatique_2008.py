"""Écrits d’informatique de Polytechnique et des ENS, session 2008."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2008,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2008/sujet-2008_mpi_sujet_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2008/rapport-2008-mp_ecrit_informatique.pdf",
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
        2008,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2008/sujet-ecrit-2008-i_mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2008/rapport-2008-i_ecrit_mathematiques_informatique.pdf",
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
        2008,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2008.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2008/MP_INFO_X_1_2008.rapport.pdf",
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. Le problème étudie les cordes, une représentation arborescente des chaînes"
            " de caractères."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique",
        2008,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2008.pdf",
        None,
        sujet_provenance=(
            "La garde indique l’École polytechnique. Le cahier d’informatique pour les "
            "filières PSI et PT dure deux heures et porte sur le thème « Lissage de vecteurs "
            "obliques »."
        ),
    ),
]
