"""Épreuves du concours Droit-économie de l’ENS Rennes, session 2022."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Composition d’ordre économique",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-economie-e-crit-2022_1657700483173-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-economie-ecrit-d-e-2022_1668097825151-pdf",
        sujet_provenance=(
            "La composition de quatre heures porte sur l’avenir de la politique monétaire "
            "conventionnelle."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit civil",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-civil-2022_1657700500403-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-droit-civil-ecrit-d-e-2022_1668097839467-pdf",
        sujet_provenance=(
            "La composition de droit civil porte sur les preuves du contrat et de la propriété."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit commercial",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-commercial-2022_1657700515089-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-droit-commercial-ecrit-d-e-2022_1668097859379-pdf",
        sujet_provenance=(
            "L’option demande un commentaire de l’arrêt de la chambre commerciale du 22 mai "
            "2019, pourvoi 17-13.565."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit public",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-public-2022_1657700525822-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-option-droit-public-d-e-2022_1674657418520-pdf",
        sujet_provenance=(
            "L’option porte sur la décision 2021-940 QPC du Conseil constitutionnel, Société "
            "Air France."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Mathématiques appliquées",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-math-d-e-2022_1657700542172-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-mathematiques-d-e-2022_1668097871100-pdf",
        sujet_provenance=(
            "L’option porte le titre « Mathématiques appliquées et statistiques ». Le sujet "
            "et le rapport présentent trois exercices."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Économie (oral)",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/annales-e-preuve-orale-d-e-conomie-d-e-2022_1683016679967-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-economie-oral-d-e-2022_1668097918939-pdf",
        sujet_provenance=("Le jury publie 24 intitulés de l’oral d’économie sur une page."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Entretien (oral)",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/annales-e-preuve-orale-d-entretien-d-e-2022_1683016709342-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-de-jury-entretien-oral-d-e-2022_1668097934748-pdf",
        sujet_provenance=(
            "Le fascicule de 44 pages rassemble 22 sujets numérotés pour l’entretien du "
            "concours Droit-économie."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 22 dossiers d’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2022.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Droit (oral)",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/annales-e-preuve-orale-de-droit-d-e-2022_1668101846031-pdf",
        None,
        sujet_provenance=(
            "Le fascicule réunit 24 tirages de droit. Le dernier porte le numéro 27. Le "
            "premier tirage associe la preuve des faits juridiques au cas d’Adèle."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Allemand (oral)",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-lve-allemand-oral-d-e-2022_1668097981733-pdf#page=4",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-lve-allemand-oral-d-e-2022_1668097981733-pdf",
        sujet_provenance=(
            "Le jury cite les titres des trois articles page 4. Les textes distribués "
            "restent à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Allemand",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-allemand-d-e-e-crit-2022_1657700558255-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-lve-allemand-ecrit-d-e-2022_1668097892794-pdf",
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Anglais",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-anglais-d-e-e-crit-2022_1657700601752-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-du-jury-lve-anglais-e-crit-d-e-2022_1681912988606-pdf",
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Espagnol",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-espagnol-d-e-e-crit-2022_1657700618259-pdf",
        None,
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D-E",
        "Italien",
        2022,
        "https://www.ens-rennes.fr/medias/fichier/sujet-italien-d-e-e-crit-2022_1657700630352-pdf",
        None,
    ),
]
