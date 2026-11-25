"""Épreuves du concours D1 de l’ENS Rennes, session 2018."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Composition d’ordre économique",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-conomie-e-crit-d1-2018_1563804896083-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-eco-e-crit-d1-2018_1563806647735-pdf",
        sujet_provenance=(
            "Le sujet du cahier R 18 - 81 est « Le rôle de la consommation et de "
            "l’investissement dans les fluctuations de l’activité économique »."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit civil",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-civil-d1-2018_1563804920053-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-droit-civil-2018_1563806659582-pdf",
        sujet_provenance=(
            "Le sujet du cahier R 18 - 82 est « Les remèdes à la vulnérabilité du "
            "cocontractant et la réforme du droit des contrats »."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit commercial",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujets-e-preuve-a-option-d1-2018_1563804946515-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-droit-commercial-d1-2018_1563806677752-pdf",
        sujet_provenance=(
            "Le sujet du cahier R 18 - 83 est « La société à responsabilité limitée est-elle "
            "une forme sociale obsolète ? ». Le fascicule commun aux options situe cette "
            "épreuve page 2."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit public",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujets-e-preuve-a-option-d1-2018_1563804946515-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-droit-public-d1-2018_1563806698100-pdf",
        sujet_provenance=(
            "Le sujet du cahier R 18 - 83 est « La coopération intercommunale ». Le fascicule "
            "commun aux options situe cette épreuve page 2."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Mathématiques appliquées",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujets-e-preuve-a-option-d1-2018_1563804946515-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-math-d1-2018_1563806711086-pdf",
        sujet_provenance=(
            "L’option porte le titre « Mathématiques appliquées et statistiques ». Le rapport "
            "commente trois exercices de statistique, de probabilités et d’analyse. Le "
            "fascicule commun aux options situe cette épreuve aux pages 3 à 10."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Économie (oral)",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/sujets-oraux-e-conomie-d1-2018_1563804978786-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-d1-eco-oral-2018_1563807652814-pdf",
        sujet_provenance=(
            "La feuille officielle porte le titre « Sujets des oraux d’admission "
            "d’économie » et réunit 26 questions numérotées. Le rapport cite 11 exemples "
            "de tirages."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Entretien (oral)",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/"
        "textes-e-preuve-entretien-d1-2018_1563804999901-pdf",
        sujet_provenance=("Le fascicule contient 28 textes, un par page après la couverture."),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 28 textes de l’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2018.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Allemand",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-d1-allemand-e-crit-et-oral-2018_1563806798604-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-d1-allemand-e-crit-et-oral-2018_1563806798604-pdf",
        sujet_provenance=(
            "La page 2 du rapport reproduit la question de rédaction en allemand. Le texte "
            "original de la version reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Italien",
        2018,
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2018-italien-ecrit_1563806943584-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2018-italien-ecrit_1563806943584-pdf",
        sujet_provenance=(
            "La page 1 du rapport reproduit la question de rédaction en italien. Le texte "
            "original de la version reste à retrouver."
        ),
    ),
]
