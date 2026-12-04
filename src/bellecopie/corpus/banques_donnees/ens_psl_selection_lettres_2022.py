"""Épreuves de la sélection internationale Lettres de 2022 et leurs pièces institutionnelles."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        matiere,
        2022,
        _PSL + sujet,
        _PSL + rapport if rapport else None,
        sujet_provenance=precision,
    )
    for matiere, sujet, rapport, precision in (
        (
            "Cinéma — le documentaire et ses faux-semblants",
            "sujets-arts-sil2022._.pdf",
            None,
            "Sujet 1. Discuter la citation sur le cadrage et le montage avec des exemples "
            "précis. Le sujet imprime « François Nivey ». Le livre cité est de François "
            "Niney.",
        ),
        (
            "Cinéma — les choix esthétiques du documentaire",
            "sujets-arts-sil2022._.pdf",
            None,
            "Sujet 2. Commenter et discuter la proposition sur l’illusion de réalité et les"
            " choix esthétiques du film.",
        ),
        (
            "Histoire de l’art — les échanges en Europe moderne",
            "sujets-arts-sil2022._.pdf",
            None,
            "Sujet 3. Examiner les voyages des artistes, la circulation des œuvres et les "
            "collections européennes du XVe au XVIIIe siècle.",
        ),
        (
            "Droit — histoire et philosophie du contrat",
            "droit-ecrit.pdf",
            "rapport-droit-sil2022.pdf",
            "Trois questions portent sur le contrat, la quatrième sur la méthode du "
            "projet de recherche. Le rapport indique que la candidature proposée pour "
            "l’audition en droit n’a pas été retenue par le jury commun. L’école publie"
            " le sujet préparé.",
        ),
        (
            "Géographie — densité, mobilité et sobriété",
            "consignes_ecrit_sil_22.pdf",
            "rapport-geographie-sil2022.pdf",
            "Résumé critique de l’article de Jean-Pierre Orfeuil, puis discussion de ses "
            "apports et limites pour le projet de recherche. Article distribué : "
            "https://www.ens.psl.eu/sites/default/files/geo-ecrit-sil2022.pdf",
        ),
        (
            "Littérature — Erich Auerbach",
            "litterature-sil2022-1.pdf",
            "rapport-litterature-sil_2022.pdf",
            "Sujet 1. Commentaire organisé de deux heures. Mimésis et la représentation du "
            "destin dans les fragments du quotidien.",
        ),
        (
            "Littérature — Jean-Michel Maulpoix",
            "litterature-sil2022-2.pdf",
            "rapport-litterature-sil_2022.pdf",
            "Sujet 2. Commentaire organisé de deux heures. La poésie de son temps dans « "
            "Pour un lyrisme critique ».",
        ),
        (
            "Littérature — Christa Wolf",
            "litterature-sil2022-3.pdf",
            "rapport-litterature-sil_2022.pdf",
            "Sujet 3. Commentaire organisé de deux heures. L’écriture du mythe dans « De "
            "Cassandre à Médée ».",
        ),
        (
            "Philosophie — Levinas et l’insomnie",
            "philo-ecrit-sil2022-1.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet 1 du 7 février 2022. Extrait du Temps et l’Autre, page 27 de "
            "l’édition PUF de 1983.",
        ),
        (
            "Philosophie — Nietzsche et l’éternel retour",
            "philo-ecrit-sil2022-2.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet 2 du 7 février 2022. Le passage du démon correspond au paragraphe 341 du"
            " Gai Savoir. Le feuillet porte le numéro 381.",
        ),
        (
            "Philosophie — Foucault et le pouvoir",
            "philo-ecrit-sil2022-3.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet 3 du 7 février 2022. Extrait de La Volonté de savoir.",
        ),
        (
            "Philosophie — Aristote et la vertu",
            "philo-ecrit-sil2022-4.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet 4 du 7 février 2022. Extrait du livre II de l’Éthique à Nicomaque.",
        ),
        (
            "Économie — la fin de la croissance",
            "eco-ecrits-sil2022.pdf",
            "rapport_sil_economie_2022.pdf",
            "Sujet individuel 1 du feuillet des deux écrits.",
        ),
        (
            "Économie — les instruments de la politique climatique",
            "eco-ecrits-sil2022.pdf",
            "rapport_sil_economie_2022.pdf",
            "Sujet individuel 2 du feuillet des deux écrits.",
        ),
        (
            "Littérature — Dora Bruder de Patrick Modiano (oral)",
            "litterature-oral-sil2022.pdf",
            "rapport-litterature-sil_2022.pdf",
            "Début du deuxième chapitre. Le narrateur cherche à se procurer l’acte de "
            "naissance de Dora Bruder. Une heure de préparation, vingt minutes de "
            "commentaire et dix minutes d’entretien.",
        ),
        (
            "Droit — la division du travail social selon Durkheim (oral)",
            "droit-oral.pdf",
            "rapport-droit-sil2022.pdf",
            "Commentaire d’un extrait de De la division du travail social. Le rapport "
            "indique que la candidature proposée pour l’audition en droit n’a pas été "
            "retenue par le jury commun. L’école publie le sujet préparé.",
        ),
        (
            "Économie — à quoi sert l’éducation (oral)",
            "eco-oraux-sil2022.pdf",
            "rapport_sil_economie_2022.pdf",
            "Sujet individuel 1 du feuillet des deux oraux.",
        ),
        (
            "Économie — décroissance ou croissance verte (oral)",
            "eco-oraux-sil2022.pdf",
            "rapport_sil_economie_2022.pdf",
            "Sujet individuel 2 du feuillet des deux oraux.",
        ),
        (
            "Philosophie — le rêve, source d’erreur ou de vérité (oral)",
            "philo-oraux-sil2022.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet individuel 1 du 8 février, quinze minutes d’exposé puis quinze minutes "
            "d’entretien.",
        ),
        (
            "Philosophie — la différence ontologique chez Heidegger (oral)",
            "philo-oraux-sil2022.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet individuel 2 du 8 février, quinze minutes d’exposé puis quinze minutes "
            "d’entretien.",
        ),
        (
            "Philosophie — le concept de norme selon Canguilhem (oral)",
            "philo-oraux-sil2022.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet individuel 3 du 8 février, quinze minutes d’exposé puis quinze minutes "
            "d’entretien.",
        ),
        (
            "Philosophie — la natalité chez Hannah Arendt (oral)",
            "philo-oraux-sil2022.pdf",
            "rapport-philo-sil2022.pdf",
            "Sujet individuel 4 du 8 février, quinze minutes d’exposé puis quinze minutes "
            "d’entretien.",
        ),
        (
            "Histoire de l’art — le cabinet de porcelaine de Charlottenburg (oral)",
            "sujets-arts-sil2022._.pdf",
            None,
            "Consigne à la page 1 et trois vues à la page 2. Commenter le décor, puis "
            "élargir aux chinoiseries ou à la porcelaine dans l’Europe du XVIIIe siècle.",
        ),
        (
            "Cinéma — commentaire de film (oral)",
            "sujets-arts-sil2022._.pdf",
            None,
            "La page 1 identifie un commentaire de film et donne le lien de visionnage. Le "
            "titre et le contenu de l’extrait restent à vérifier. Lien indiqué par le jury "
            ": https://www.youtube.com/watch?v=IkxBoGYu1-w",
        ),
    )
]

EPREUVES.append(
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Géographie — présentation du projet de recherche (oral)",
        2022,
        "https://web.archive.org/web/20240712023654id_/https://www.ens.psl.eu/sites/default/files/consignes_oral_sil_22.pdf",
        "https://www.ens.psl.eu/sites/default/files/rapport-geographie-sil2022.pdf",
        sujet_provenance=(
            "Le feuillet demande dix minutes sur le rôle de l’urbaniste face aux enjeux "
            "environnementaux et sociaux. Le rapport décrit dix minutes de présentation du "
            "projet suivies de dix minutes d’entretien et compte une seule candidate "
            "admissible. L’ENS publie le feuillet et le rapport pour le même oral."
        ),
    )
)
