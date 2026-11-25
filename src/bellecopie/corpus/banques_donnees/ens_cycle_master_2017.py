"""Écrits du concours cycle master des ENS Paris-Saclay et Rennes, session 2017."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Français et culture générale",
        2017,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_SE_2C_Math_FrancaisV2.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_RO_2C_Math_Francais.pdf",
        sujet_provenance=(
            "Le sujet demande un résumé de 380 mots et un développement au choix à partir "
            "d’un texte d’Antoine Houlou. Le rapport classé à l’oral par le portail "
            "commente bien ces deux exercices écrits."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 1",
        2017,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_SE_2C_Math1.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_RO_2C_Maths1.pdf",
        sujet_provenance=(
            "Le cahier 2C7121 porte sur les itérations de polynômes complexes. Le rapport "
            "de mathématiques générales, classé à l’oral par le portail, décrit ce problème "
            "de dynamique holomorphe."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques 2",
        2017,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_SE_2C_Maths2.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_RO_2C_Maths_Probas-Stats.pdf",
        sujet_provenance=(
            "Le cahier 2C7122 laisse le choix entre probabilités et statistique et analyse "
            "numérique. Le rapport principal porte sur l’option de probabilités, consacrée "
            "aux quantiles. Un second rapport décrit l’option d’analyse numérique."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Rapport de l’option analyse numérique",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2017_SE_2C_Math_Analyse_Num.pdf",
            ),
        ),
    ),
]
