"""Épreuves du concours D1 de l’ENS Rennes, session 2017."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Composition d’ordre économique",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/economie-sujet-d1-2017_1513242479007-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-e-crit-economie-d1-2017_1515597489541-pdf",
        sujet_provenance=(
            "Le cahier R 17 - 81 propose « Dans quelle mesure 10 années de crise financière "
            "ont-elles affecté la conduite de la politique économique ? »."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit civil",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/droit-civil-sujet-d1-2017_1513242490806-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-civil-2017_1515597502522-pdf",
        sujet_provenance=("Le cahier R 17 - 82 propose « Le contenu du contrat »."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit commercial",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujets-options-d1-2017_1513242503958-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-commercial-2017_1515597519479-pdf",
        sujet_provenance=(
            "Le cahier R 17 - 83 propose « Les enjeux des opérations sur fonds de commerce "
            "». Les deux options de droit figurent page 2 du fascicule."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit public",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujets-options-d1-2017_1513242503958-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-droit-public-2017_1515597534415-pdf",
        sujet_provenance=(
            "Le cahier R 17 - 83 propose « Le contrôle des autorités administratives "
            "indépendantes et des autorités publiques indépendantes ». Les deux options de "
            "droit figurent page 2 du fascicule."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Mathématiques appliquées",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujets-options-d1-2017_1513242503958-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-math-d1-2017_1515597549976-pdf",
        sujet_provenance=(
            "Le cahier R 17-83 place les mathématiques appliquées et statistiques aux pages 3 à 10."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Économie (oral)",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/rapport-oral-e-conomie-d1-2017_1515597631710-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-oral-e-conomie-d1-2017_1515597631710-pdf",
        sujet_provenance=(
            "Le jury donne 10 exemples de sujets effectivement tirés, page 2 de son "
            "rapport. Le fascicule exhaustif des tirages reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Entretien (oral)",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/"
        "textes-entretien-oral-d1-2017-1_1513244539130-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-oral-entretien-d1-2017_1515597644578-pdf",
        sujet_provenance=(
            "Le fascicule contient 27 textes, un par page après la couverture. "
            "Le rapport du jury accompagne le sujet."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Index des 27 textes de l’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2017.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Allemand",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujet-lv-d1-2017_1513242514196-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-allemand-e-crit-d1-2017_1515597621635-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 2."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Anglais",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujet-lv-d1-2017_1513242514196-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-anglais-e-crit-d1-2017_1515597563898-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 3."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Espagnol",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujet-lv-d1-2017_1513242514196-pdf#page=4",
        "https://www.ens-rennes.fr/medias/fichier/rapport-espagnol-e-crit-d1-2017_1515597587849-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 4."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Italien",
        2017,
        "https://www.ens-rennes.fr/medias/fichier/sujet-lv-d1-2017_1513242514196-pdf#page=5",
        None,
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 5."
        ),
    ),
]
