"""Épreuves du concours Droit-économie de l’ENS Rennes, session 2023."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Composition d’ordre économique",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/sujet-economie-2023_1682689319222-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-e-crit-e-conomie-d-e-2023_1699435786817-pdf",
        sujet_provenance=(
            "La composition de quatre heures interroge la place de la défense de la "
            "concurrence dans les politiques publiques."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit civil",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-civil-2023_1682689329757-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-e-crit-droit-civil-d-e-2023_1694185984301-pdf",
        sujet_provenance=(
            "La composition de droit civil porte sur la malhonnêteté du cocontractant."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit commercial",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-droit-commmercial-2023_1682689343621-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-e-crit-droit-commercial-d-e-2023_1694186006015-pdf",
        sujet_provenance=(
            "La décision à commenter est l’arrêt de la Cour de cassation du 10 février 2021, "
            "pourvoi 19-10.006."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit public",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-droit-public-2023_1682689354582-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-ecrit-droit-public-d-e-2023_1700577043989-pdf",
        sujet_provenance=(
            "Le sujet demande de commenter l’ordonnance du Conseil d’État du 11 janvier 2022, "
            "numéro 460002."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Mathématiques appliquées",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-math-2023_1682689379085-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-e-crit-mathe-matiques-d-e-2023_1694186030252-pdf",
        sujet_provenance=(
            "L’option porte le titre « Mathématiques appliquées et statistiques ». Les trois "
            "exercices portent sur les statistiques, l’étude de fonctions et les "
            "probabilités."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Économie (oral)",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/annales-oral-eco-d-e-2023_1698767962419-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-e-conomie-d-e-2023_1699435898347-pdf",
        sujet_provenance=("Le jury publie 23 intitulés de l’oral d’économie sur une page."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Entretien (oral)",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/annales-entretien-2023_1713878315473-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-entretien-d-e-2023_1694186071911-pdf",
        sujet_provenance=(
            "Le fascicule de 62 pages rassemble 23 sujets numérotés pour l’entretien du "
            "concours Droit-économie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 23 dossiers d’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2023.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit (oral)",
        2023,
        "https://www.ens-rennes.fr/medias/fichier/annales-oral-droit-2023_1698744431920-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-droit-d-e-2023_1698421485423-pdf",
        sujet_provenance=(
            "Le fascicule réunit 23 tirages de droit. Le dernier porte le numéro 26. Les "
            "tirages associent une question de droit et un cas pratique."
        ),
    ),
]
