"""Archives des concours de l’ENS-PSL, session 2018."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2018, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Économie — immigration et marché du travail (oral)",
            "https://www.ens.psl.eu/sites/default/files/sujet%20Oral%20SIL%202018.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_sil_economie_2018.pdf",
            "Le sujet en anglais fournit des documents que le candidat peut mobiliser "
            "dans sa présentation.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — qu’est-ce que la technique (oral)",
            "https://www.ens.psl.eu/sites/default/files/2018_et.classiques-oral.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport-sil18-etudes-classiques.pdf",
            "Étudier la notion de technique à partir des trois textes distribués.",
        ),
        (
            "Sélection internationale Lettres",
            "Cinéma — Stromboli de Rossellini (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20cinema%20SIL.pdf",
            None,
            "Le feuillet prescrit le commentaire d’un extrait de Stromboli (1950). Il "
            "donne la durée de préparation et de passage. La séquence montrée reste à "
            "identifier.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — Achin et la féminisation du métier de député (oral)",
            "https://www.ens.psl.eu/sites/default/files/ORAL-Et.politiques2018-1.pdf",
            None,
            "Commenter les représentations du métier de député à partir de l’article de "
            "Catherine Achin.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — Bustamante et les politiques culturelles (oral)",
            "https://www.ens.psl.eu/sites/default/files/ORAL-Et.politiquesSIL%202018-2.pdf",
            None,
            "Commenter l’extrait sur la circulation internationale de modèles de "
            "politiques culturelles.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Monteil et l’Histoire des Français (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20SIL2018-1.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Commenter le document extrait du tome IV de l’Histoire des Français des divers États.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Ginzburg et les preuves de l’historien (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20SIL2018-2.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Commenter l’extrait du Juge et l’historien de Carlo Ginzburg.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Panafieu et la diplomatie à Varsovie (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20SIL2018-3.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Commenter la pièce adressée à Aristide Briand de Varsovie le 24 août 1921.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Renan et la nation (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20SIL2018-4.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Commenter le texte de la conférence de Renan du 11 mars 1882.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — le Bulletin périodique de la presse turque (oral)",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20oral%20SIL2018-5.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Commenter l’extrait du bulletin n° 43 de 1925.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire de l’art — la mort (oral)",
            "https://www.ens.psl.eu/sites/default/files/SIL-Histoire%20de%20l_Art%20sujet%20ORAL%202018.pdf",
            "https://www.ens.psl.eu/sites/default/files/sil_2018_rapport_ha.pdf",
            "Le feuillet porte un millésime 2014 et comprend cinq reproductions. Le "
            "rapport de 2018 annonce quatre documents puis énumère, page 2, cinq œuvres de "
            "Mantegna, Bontemps, O’Sullivan, Grosz et Jan Fabre. La cinquième œuvre est "
            "Skull with the Keys of Hell (2013).",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Olivier Rolin et Tigre en papier (oral)",
            "https://www.ens.psl.eu/sites/default/files/oral-SIL2018-litt.1.pdf",
            None,
            "Commenter le passage du roman Tigre en papier.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Cendrars et La Guerre au Luxembourg (oral)",
            "https://www.ens.psl.eu/sites/default/files/oral-SIL2018-litt.2.pdf",
            None,
            "Commenter le poème de Blaise Cendrars.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Assia Djebar et L’Amour, la fantasia (oral)",
            "https://www.ens.psl.eu/sites/default/files/oral-SIL2018-litt.4.pdf",
            None,
            "Commenter le passage du roman d’Assia Djebar.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — La reconnaissance (oral)",
            "https://www.ens.psl.eu/sites/default/files/Philo-oral-1.pdf",
            None,
            "Développer et commenter le sujet « La reconnaissance ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Science et idéologie (oral)",
            "https://www.ens.psl.eu/sites/default/files/Philo-oral-2.pdf",
            None,
            "Développer et commenter le sujet « Science et idéologie ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — L’émancipation (oral)",
            "https://www.ens.psl.eu/sites/default/files/Philo-oral-3.pdf",
            None,
            "Développer et commenter le sujet « L’émancipation ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Littérature et philosophie (oral)",
            "https://www.ens.psl.eu/sites/default/files/Philo-oral-4.pdf",
            None,
            "Développer et commenter le sujet « Littérature et philosophie ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Qu’est-ce qu’une analyse (oral)",
            "https://www.ens.psl.eu/sites/default/files/Philo-oral-5.pdf",
            None,
            "Développer et commenter le sujet « Qu’est-ce qu’une analyse ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Wagner et les élites de la mondialisation (oral)",
            "https://www.ens.psl.eu/sites/default/files/ORAL-sociologieSIL%202018-1.pdf",
            None,
            "Commenter le passage sur l’espace scolaire dans Les Nouvelles Élites de la "
            "mondialisation.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Matonti et les intellectuels communistes (oral)",
            "https://www.ens.psl.eu/sites/default/files/SujetOralSociologie2018-2.pdf",
            None,
            "Commenter le passage sur l’enquête menée par Frédérique Matonti auprès "
            "d’intellectuels communistes.",
        ),
    )
]
