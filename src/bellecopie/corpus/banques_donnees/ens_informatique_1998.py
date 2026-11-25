"""Écrits d’informatique de Polytechnique et des ENS, session 1998."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        1998,
        "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-b363c932686200e0f213",
        None,
        sujet_provenance=(
            "Le sujet de trois heures étudie la reconnaissance de motifs et les automates en "
            "ligne. L’Union des professeurs de classes préparatoires scientifiques conserve le "
            "cahier de sept pages."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Corrigé de Mme Lannaud conservé par l’UPS (6 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-07991c09e2088d9bfeb8",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Groupes C/S, M et I",
        "Informatique",
        1998,
        "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-373928d79b341c35e3b7",
        None,
        sujet_provenance=(
            "Le cahier commun à Ulm et Lyon nomme les groupes C/S, M et I. Le sujet de quatre "
            "heures porte sur les réseaux de Petri, les automates à multiplicités et un modèle "
            "du jeu de Tetris. L’Union des professeurs de classes préparatoires scientifiques en "
            "conserve les quinze pages."
        ),
    ),
]
