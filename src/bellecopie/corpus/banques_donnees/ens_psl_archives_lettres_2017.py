"""Archives des concours de l’ENS-PSL, session 2017."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2017, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Anthropologie — Max Gluckman et la ville",
            "https://www.ens.psl.eu/sites/default/files/anthropologie-ecrit-si17.pdf",
            None,
            "Commentaire sur la situation de l’habitant et du travailleur en ville, à "
            "partir des connaissances et de l’expérience de terrain.",
        ),
        (
            "Sélection internationale Lettres",
            "Études cognitives — contrôle et géométrie",
            "https://www.ens.psl.eu/sites/default/files/etudes-cognitives-ecrit.pdf",
            None,
            "Deux articles accompagnent les questions sur la perception de régularités "
            "illusoires et les connaissances géométriques.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — la perspective transnationale",
            "https://www.ens.psl.eu/sites/default/files/et.politique-ecrit-si17.pdf",
            None,
            "Commenter le texte de Blaise Wilfert-Portal, puis discuter les apports et "
            "les objets d’une perspective transnationale en science politique.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Hélène Merlin-Kajman et la lecture",
            "https://www.ens.psl.eu/sites/default/files/litterature-ecrit.pdf",
            "https://www.ens.psl.eu/sites/default/files/ens_rapport_sil_litterature_2017.pdf",
            "Discuter les fonctions de la lecture littéraire à partir du passage proposé "
            "et d’expériences de lecture.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — liberté et fers",
            "https://www.ens.psl.eu/sites/default/files/philo-ecrit-sil17.pdf",
            None,
            "Commenter la phrase de Rousseau tirée de l’ouverture du Contrat social.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — la mondialisation des sociétés",
            "https://www.ens.psl.eu/sites/default/files/sociologie-ecrit-si17.pdf",
            None,
            "Discuter la reconfiguration des sociétés contemporaines et le passage "
            "d’Abram de Swaan sur l’hétérogénéisation locale et l’homogénéisation "
            "globale.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — la poésie chez Platon (oral)",
            "https://www.ens.psl.eu/sites/default/files/lettres-classiques-ecrit1.pdf",
            None,
            "Les deux dossiers posent la même question sur trois extraits grecs traduits."
            " La feuille rangée sous les écrits porte explicitement la mention d’un oral "
            "de vingt minutes suivi d’un entretien de dix minutes.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — solitude et dialogue intérieur chez Sénèque (oral)",
            "https://www.ens.psl.eu/sites/default/files/lettres-classiques-ecrit2.pdf",
            None,
            "La feuille rangée sous les écrits prescrit un oral de vingt minutes, puis "
            "dix minutes de questions sur trois textes latins traduits.",
        ),
    )
]
