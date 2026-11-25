"""Épreuves du concours D1 de l’ENS Rennes, session 2015."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Composition d’ordre économique",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujet-d1-eco-2015_1459930564201-pdf",
        None,
        sujet_provenance=("La dissertation proposée est « Information et marchés »."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit civil",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujet-d1-droit-civil-2015_1459930583860-pdf",
        "https://www.ens-rennes.fr/medias/fichier/droit-civil-d1-rapport-jury-2015_1453310923879-pdf",
        sujet_provenance=("La dissertation proposée est « L’information du cocontractant »."),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit commercial",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujet-d1-epreuve-a-options-2015_1505898697484-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/droit-commercial-d1-rapport-jury-2015_1453310960457-pdf",
        sujet_provenance=(
            "La dissertation proposée est « La formation de la société ». Les deux options "
            "de droit occupent la page 2 du cahier R 15-83."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit public",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujet-d1-epreuve-a-options-2015_1505898697484-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/droit-public-d1-rapport-jury-2015_1448642442932-pdf",
        sujet_provenance=(
            "La dissertation proposée est « Ordre public et police administrative ». Les "
            "deux options de droit occupent la page 2 du cahier R 15-83."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Mathématiques appliquées",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujet-d1-epreuve-a-options-2015_1505898697484-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/math-d1-rapport-jury-2015_1448641915009-pdf",
        sujet_provenance=(
            "Le cahier R 15-83 réunit les options. Les mathématiques appliquées et "
            "statistiques occupent les pages 3 à 9."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Économie (oral)",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujets-d1-oral-economie-2015_1459930762941-pdf",
        "https://www.ens-rennes.fr/medias/fichier/economie-oral-d1-rapport-jury-2015_1448642434068-pdf",
        sujet_provenance=(
            "La liste officielle donne 29 intitulés. « Les anticipations » figure aux "
            "rangs 13 et 26. Le rapport cite 12 exemples de tirages."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Entretien (oral)",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/"
        "entretien-e-preuve-orale-admission-d1-2015-partie-1_1456757479708-pdf",
        sujet_provenance=(
            "Les deux fascicules contiennent respectivement 13 et 14 textes, "
            "un par page après la couverture."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Deuxième fascicule de l’entretien (14 textes)",
                "https://www.ens-rennes.fr/medias/fichier/"
                "sujets-d1-entretien-oral-2015-partie-2_1461836161465-pdf",
            ),
            DocumentComplementaire(
                "sujet",
                "Index des 27 textes de l’entretien",
                "https://github.com/knoel99/corriges-concours/blob/master/campagnes/x-ens/"
                "entretiens-rennes/2015.tsv",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Allemand",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujets-d1-langues-vivantes-2015_1459930616550-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/allemand-e-crit-d1-rapport-jury-2015_1448641854309-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 2."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Anglais",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujets-d1-langues-vivantes-2015_1459930616550-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/anglais-e-crit-d1-rapport-jury-2015_1448641891115-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 3."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Espagnol",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujets-d1-langues-vivantes-2015_1459930616550-pdf#page=4",
        None,
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 4."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Italien",
        2015,
        "https://www.ens-rennes.fr/medias/fichier/sujets-d1-langues-vivantes-2015_1459930616550-pdf#page=5",
        "https://www.ens-rennes.fr/medias/fichier/italien-d1-rapport-jury-2015_1448641902648-pdf",
        sujet_provenance=(
            "Le cahier commun de langues réunit la version et la question de rédaction de "
            "cette langue à la page 5."
        ),
    ),
]
