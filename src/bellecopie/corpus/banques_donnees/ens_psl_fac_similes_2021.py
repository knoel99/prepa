"""Sujets de l’ENS-PSL retrouvés dans les archives du Web pour la session 2021."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "CNEL Lettres",
        "Euripide — Hécube et Hélène dans Les Troyennes",
        2021,
        "https://web.archive.org/web/20240925211921id_/https://www.ens.psl.eu/sites/default/files/dsa-8-sujet_epreuve_ecrite.pdf",
        sujet_provenance=(
            "Exemplaire 8 du 9 juin 2021. Expliquer la réfutation d’Hélène par Hécube aux "
            "vers 969 à 1009 et la relier au projet de recherche. L’exemplaire 12 donne le "
            "même passage et la même consigne. Fac-similé du document de l’ENS conservé "
            "par Internet Archive."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Exemplaire 12 de l’écrit sur Euripide",
                "https://web.archive.org/web/20240921102122id_/https://www.ens.psl.eu/sites/default/files/dsa-12-sujet_epreuve_ecrite.pdf",
            ),
        ),
    ),
]
