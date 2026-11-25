"""Écrits d’informatique de Polytechnique et des ENS, session 2003."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2003,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2003/sujet-2003-ecrit-mp_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-mp/rapport-de-jury-session-2003/rapport-2003-mp_ecrit_informatique.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. La garde identifie aussi la filière PC, groupe I, pour Paris et"
            " Lyon. Les autres groupes de MP sont précisés séparément sur la garde."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques-informatique",
        2003,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2003/sujet-ecrit-2003-info_mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2003/rapport-2003-i_ecrit_mathematiques_informatique.pdf",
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
        2003,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2003.pdf",
        "https://www.doc-solus.fr/prepa/sci/adc/pdf/rapports.pdf/2003/MP_INFO_X_1_2003.rapport.pdf",
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. Le problème porte sur le routage dans un réseau arborescent. Il étudie les"
            " adresses, les chemins et la recherche d’un ancêtre commun."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique facultative",
        2003,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2003.pdf",
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2003.pdf#page=5",
        sujet_provenance=(
            "Le cahier de l’École polytechnique porte sur le codage cyclique. Le sujet "
            "occupe les pages 1 à 4 et le rapport du correcteur, les pages 5 à 8."
        ),
    ),
]
