"""Épreuves du concours Droit-économie de l’ENS Rennes, session 2021."""

from ..banques import DocumentComplementaire, EpreuveExterne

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
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Économie (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oral-e-conomie-d-e-2021_1652428400884-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-economie-2021_1634310472130-pdf",
        sujet_provenance=(
            "La feuille d’économie donne 27 intitulés. Le jury commente deux autres exemples "
            "à la page 2 du rapport."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oral-de-droit-d-e-2021_1646918095041-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-de-droit-d-e-2021_1634310491567-pdf",
        sujet_provenance=(
            "Le fascicule réunit 23 tirages sur 23 pages. Les numéros imprimés vont de 1 à "
            "26, avec les numéros 11, 17 et 19 absents."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Entretien (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oral-entretien-d-e-2021_1652428552354-zip",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-entretien-2021_1634310500876-pdf",
        sujet_provenance=(
            "L’ENS Rennes distribue les 23 dossiers de l’entretien sous forme d’une archive "
            "ZIP. Les noms des fichiers vont de 1 à 27, avec quatre numéros absents, 3, 5, "
            "19 et 23."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 23 dossiers d’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2021.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Allemand (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oraux-allemand-d-e-2021_1652428589168-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-allemand-d-e-2021_1634310558037-pdf",
        sujet_provenance=("Le fascicule distribué comporte 4 billets."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Allemand",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-allemand-2021_1631710089351-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-allemand-ecrit-d-e-2021_1634310297073-pdf",
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Anglais (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oraux-anglais-d-e-2021_1652428630096-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-oral-anglais-d-e-2021_1634310546626-pdf",
        sujet_provenance=("Le fascicule distribué comporte 7 billets."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Anglais",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-anglais-2021_1631710099168-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-anglais-ecrit-d-e-2021_1634139985259-pdf",
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Chinois (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oraux-chinois-d-e-2021_1652428640712-pdf",
        None,
        sujet_provenance=("Le fascicule distribué comporte un billet."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Espagnol (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oraux-espagnol-d-e-2021_1652428648736-pdf",
        None,
        sujet_provenance=("Le fascicule distribué comporte 5 billets."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Espagnol",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-espagnol-2021_1631710136869-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-espagnol-ecrit-d-e-2021_1634140018150-pdf",
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Italien (oral)",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/annales-oraux-italien-d-e-2021_1652428658992-pdf",
        None,
        sujet_provenance=("Le fascicule distribué comporte un billet."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Italien",
        2021,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-crit-italien-2021_1631710145627-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-italien-ecrit-d-e-2021-1_1634140087200-pdf",
    ),
]
