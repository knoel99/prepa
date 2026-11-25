"""Épreuves du concours D1 de l’ENS Rennes, session 2016."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Composition d’ordre économique",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-conomie-d1-2016_1476109137855-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-e-conomie-e-crit-d1-2016_1478511522326-pdf",
        sujet_provenance=(
            "Le sujet de dissertation du cahier R 16-81 cite Milton Friedman. « La monnaie "
            "est une chose trop sérieuse pour la confier aux banquiers centraux »."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit civil",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-droit-civil-d1-2016_1476109220114-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-civil-e-crit-d1-2016_1478511463550-pdf",
        sujet_provenance=("Le cahier R 16 - 82 propose « Propriété et responsabilité »."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit commercial",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-droit-commercial-et-droit-public-d1-2016_1476109233660-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-commercial-d1-2016_1478511479859-pdf",
        sujet_provenance=(
            "Le cahier R 16 - 83 propose « Le droit des tiers et des associés dans la "
            "société en participation ». Les deux options de droit figurent page 2 du "
            "fascicule."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit public",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-droit-commercial-et-droit-public-d1-2016_1476109233660-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-public-e-crit-d1-2016_1478511500405-pdf",
        sujet_provenance=(
            "Le cahier R 16 - 83 propose « La question prioritaire de constitutionnalité ». "
            "Les deux options de droit figurent page 2 du fascicule."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Mathématiques appliquées",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-e-preuve-a-options-math-d1-2016_1476109252936-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-math-d1-2016_1478511613675-pdf",
        sujet_provenance=(
            "Le sujet de mathématiques appliquées et statistiques est publié dans un PDF "
            "distinct de sept pages."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Économie (oral)",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/rapport-e-conomie-oral-d1-2016_1478511511522-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-e-conomie-oral-d1-2016_1478511511522-pdf",
        sujet_provenance=(
            "Le jury donne 13 exemples de sujets effectivement tirés, page 2 de son "
            "rapport. Le fascicule exhaustif des tirages reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Entretien (oral)",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/"
        "sujet-des-oraux-entretien-d1-2016_1478509368429-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-entretien-oral-d1-2016_1478511551245-pdf",
        sujet_provenance=(
            "Le fascicule contient 27 textes, un par page après la couverture. "
            "Le rapport du jury accompagne le sujet."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 27 textes de l’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2016.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Allemand",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-allemand-e-crit-d1-2016_1476109339566-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-allemand-e-crit-d1-2016_1478511418470-pdf",
        sujet_provenance=(
            "Le feuillet d’une page contient la version et la question de rédaction."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Anglais",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-anglais-e-crit-d1-2016_1476109326966-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-anglais-e-crit-d1-2016_1478511444714-pdf",
        sujet_provenance=(
            "Le feuillet d’une page contient la version et la question de rédaction."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Espagnol",
        2016,
        "https://www.ens-rennes.fr/medias/fichier/sujet-espagnol-e-crit-d1-2016_1476109350390-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-espagnol-e-crit-d1-2016_1478511563650-pdf",
        sujet_provenance=(
            "Le feuillet d’une page contient la version et la question de rédaction."
        ),
    ),
]
