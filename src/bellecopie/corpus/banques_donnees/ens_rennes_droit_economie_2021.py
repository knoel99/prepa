"""Écrits du concours Droit-économie de l’ENS Rennes, session 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Composition d’ordre économique",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-e-conomie-2021_1631710046581-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-economie-ecrit-d-e-2021_1645007204835-pdf",
        sujet_provenance=(
            "La garde R 21 - 330 donne pour sujet « Assiste-t-on actuellement à un retour de "
            "la politique budgétaire ? »."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit civil",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-droit-civil-2021_1631710064517-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-droit-civil-d-e-2021_1634139957430-pdf",
        sujet_provenance=("La garde R 21 - 331 donne pour sujet « L’incapable face au contrat. »."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit commercial",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-e-preuve-a-options-2021_1631710076477-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-droit-commercial-d-e-2021_1634139968713-pdf",
        sujet_provenance=(
            "Le sujet demande de commenter une décision. Cour de cassation, chambre "
            "commerciale, 10 avril 2019, n° 17-28.834. Le fascicule commun aux options situe "
            "cette épreuve page 2."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit public",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-e-preuve-a-options-2021_1631710076477-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-droit-public-d-e-2021_1634310446428-pdf",
        sujet_provenance=(
            "Le sujet demande de commenter une décision. Tribunal des conflits, 2 novembre "
            "2020, n° C4196, avec annexe Effimieff (28 mars 1955, n° C01525). Le fascicule "
            "commun aux options situe cette épreuve aux pages 3 à 5."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Mathématiques appliquées",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-e-preuve-a-options-2021_1631710076477-pdf#page=6",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-math-d-e-2021_1634310361523-pdf",
        sujet_provenance=(
            "L’option porte le titre « Mathématiques appliquées et statistiques ». Trois "
            "exercices sont proposés, avec une table de la loi normale en annexe. Le "
            "fascicule commun aux options situe cette épreuve aux pages 6 à 11."
        ),
    ),
]
