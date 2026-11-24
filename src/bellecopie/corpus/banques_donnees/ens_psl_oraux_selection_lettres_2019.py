"""Archives des concours de l’ENS-PSL, session 2019."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2019, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Archéologie — l’exploitation rurale à Rome (oral)",
            "https://www.ens.psl.eu/sites/default/files/archeologie-oral-sil2019.pdf",
            None,
            "Classé en archéologie dans l’index, le feuillet porte l’en-tête « Études "
            "classiques ». Trois textes permettent de comparer la conception du domaine "
            "rural sous la République et sous l’Empire.",
        ),
        (
            "Sélection internationale Lettres",
            "Économie — les défis du vieillissement (oral)",
            "https://www.ens.psl.eu/sites/default/files/economie-oral-sil2019.pdf",
            None,
            "Traiter les défis du vieillissement dans les pays développés à partir du "
            "dossier bilingue.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — Thucydide et la puissance (oral)",
            "https://www.ens.psl.eu/sites/default/files/lettres-classiques-oral-sil2019-1.pdf",
            None,
            "Expliquer, à partir de trois textes, le principe de puissance dans La Guerre"
            " du Péloponnèse.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — vêtement et jugement moral à Rome (oral)",
            "https://www.ens.psl.eu/sites/default/files/lettres-calssiques-oral-sil2019-2.pdf",
            None,
            "Mettre en relation le vêtement et le jugement moral à partir des trois "
            "textes distribués.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — Cardon et les algorithmes (oral)",
            "https://www.ens.psl.eu/sites/default/files/sociologie-etudes-politiques-sil2019.pdf",
            None,
            "Commenter le passage d’À quoi rêvent les algorithmes sur la manière dont les"
            " calculs représentent le monde.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — le Bernin à Paris (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral-sil2019-1.pdf",
            None,
            "Commenter le passage du journal de voyage de Paul Fréart de Chantelou.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — les domaines de Saint-Denis au temps de Suger (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral-sil2019-2.pdf",
            None,
            "Commenter le témoignage de Suger sur la gestion du domaine de l’abbaye.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Billault et la police à Paris (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral-sil2019-3.pdf",
            None,
            "Commenter le rapport de Billault à l’Empereur, publié le 17 septembre 1854.",
        ),
        (
            "Sélection internationale Lettres",
            "Linguistique — la télicité (oral)",
            "https://www.ens.psl.eu/sites/default/files/sil_linguistique_2019_oral_fr.pdf",
            None,
            "La première partie du cahier porte sur la télicité et la divisibilité des "
            "prédicats verbaux. Les neuf pages de la version française sont conservées.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — André Gide et Thésée (oral)",
            "https://www.ens.psl.eu/sites/default/files/litterature-oral-sil2019-1.pdf",
            None,
            "Commenter le passage de Thésée.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — René Char et les Feuillets d’Hypnos (oral)",
            "https://www.ens.psl.eu/sites/default/files/litterature-oral-sil2019-2.pdf",
            None,
            "Commenter le passage des Feuillets d’Hypnos.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Rousseau et Les Confessions (oral)",
            "https://www.ens.psl.eu/sites/default/files/litterature-oral-sil2019-3.pdf",
            None,
            "Commenter le passage des Confessions.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Assia Djebar à l’Académie française (oral)",
            "https://www.ens.psl.eu/sites/default/files/litterature-oral-sil2019-5.pdf",
            None,
            "Commenter l’extrait du discours de réception d’Assia Djebar en 2006.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Les autres, est-ce l’enfer (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo.pdf",
            None,
            "Question 1 du feuillet commun. Développer et commenter le sujet « Les "
            "autres, est-ce l’enfer ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Que veut-on dire quand on parle de la mort de la métaphysique (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo.pdf",
            None,
            "Question 2 du feuillet commun. Développer et commenter le sujet « Que "
            "veut-on dire quand on parle de la mort de la métaphysique ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Quelle est la place de la parole en démocratie (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo.pdf",
            None,
            "Question 3 du feuillet commun. Développer et commenter le sujet « Quelle est"
            " la place de la parole en démocratie ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Peut-on dire de l’histoire qu’elle est dépourvue de sens (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo.pdf",
            None,
            "Question 4 du feuillet commun. Développer et commenter le sujet « Peut-on "
            "dire de l’histoire qu’elle est dépourvue de sens ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Tocqueville et ses Souvenirs (oral)",
            "https://www.ens.psl.eu/sites/default/files/sociologie-oralsil2019-1.pdf",
            None,
            "Commenter le passage autobiographique des Souvenirs à partir des questions "
            "du feuillet.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Grignon et Passeron (oral)",
            "https://www.ens.psl.eu/sites/default/files/sociologie-oral-sil2019-2.pdf",
            None,
            "Commenter l’extrait du Savant et le Populaire sur les cultures populaires.",
        ),
    )
]
