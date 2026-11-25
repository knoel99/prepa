"""Écrits d’informatique de Polytechnique et des ENS, session 2002."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        2002,
        "https://www.wikiprepa.fr/concours/data/x_option-info_mp_2002.pdf",
        None,
        sujet_provenance=(
            "Fac-similé de la composition de quatre heures de l’École polytechnique, filière"
            " MP. Le problème étudie les systèmes monétaires et les manières de rendre la "
            "monnaie avec un nombre minimal de pièces."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Informatique",
        2002,
        "https://www.wikiprepa.fr/concours/data/ens_info_mp-pc_2002.pdf",
        None,
        sujet_provenance=(
            "Le cahier de quatre heures porte sur les suites de Goodstein et les relations "
            "d’ordre. La garde rattache les groupes M, MP et MPI de la filière MP aux trois "
            "ENS, et le groupe I des filières MP et PC à Paris et Lyon. Fac-similé publié "
            "par WikiPrépa."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Mathématiques-informatique",
        2002,
        "https://www.wikiprepa.fr/concours/data/ens_maths-info_mp-pc_2002.pdf",
        None,
        sujet_provenance=(
            "Intitulé « Autour des carrés latins », le cahier de quatre heures est commun à "
            "l’ENS de Paris et à l’ENS de Lyon pour le groupe I des filières MP et PC. Le "
            "jury de 2004 présente sa propre session comme la troisième édition de "
            "l’épreuve. Fac-similé publié par WikiPrépa."
        ),
    ),
    EpreuveExterne(
        "X",
        "PSI-PT",
        "Informatique facultative",
        2002,
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2002.pdf",
        "https://fichiers.wikiprepa.fr/data/x-ens_info-commune_psi-pt_2002.pdf#page=3",
        sujet_provenance=(
            "Le cahier étudie les mesures du rayonnement gamma d’un pulsar. La garde nomme "
            "l’École polytechnique et l’ESPCI. Le rapport décrit la première édition de "
            "l’option informatique propre à l’X pour les candidats PSI et PT. Le sujet "
            "occupe les pages 1 et 2, le rapport les pages 3 à 6."
        ),
    ),
]
