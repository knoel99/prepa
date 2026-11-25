"""Informatique et mathématiques-informatique de Polytechnique et des ENS, session 1999."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Ulm-Lyon",
        "Informatique",
        1999,
        "https://stephane.gonnord.org/Info/ul99.pdf",
        None,
        sujet_provenance=(
            "Le cahier LUC 321 est commun à Ulm et Lyon. Cette épreuve de quatre heures étudie "
            "les automates cellulaires, leur réversibilité et les graphes de de Bruijn. La "
            "garde ne précise pas les groupes."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Même PDF dans les archives de l’UPS (9 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-2c307e5f157d0fa47d6b",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Groupes M, I et MP",
        "Mathématiques-informatique",
        1999,
        "https://stephane.gonnord.org/Info/lc99.pdf",
        None,
        sujet_provenance=(
            "Le cahier LCC 551 est commun à Lyon et Cachan, groupes M, I et MP. Cette "
            "composition de trois heures porte sur la représentation creuse des polynômes, "
            "leurs racines et leur signe."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        1999,
        "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-e76368775eb14f5d4e71",
        None,
        sujet_provenance=(
            "Le sujet de trois heures étudie les fonctions booléennes et leurs arbres de "
            "décision. L’Union des professeurs de classes préparatoires scientifiques conserve "
            "le cahier de six pages de l’École polytechnique."
        ),
    ),
]
