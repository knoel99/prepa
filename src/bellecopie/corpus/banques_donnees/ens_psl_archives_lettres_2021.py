"""Archives des concours de l’ENS-PSL, session 2021."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2021, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "CNEL Lettres",
            "Histoire — Flaubert et l’écriture du passé",
            "https://www.ens.psl.eu/sites/default/files/histoire-ecrit-cnel2021.pdf",
            None,
            "Commenter la lettre de novembre 1864 à Edma Roger des Genettes à partir de "
            "lectures historiques précises.",
        ),
        (
            "CNEL Lettres",
            "Littérature — Diderot et Richardson",
            "https://www.ens.psl.eu/sites/default/files/litteratures-ecrit-cnel_2021.pdf",
            None,
            "L’analyse d’un passage de l’Éloge de Richardson précède une réflexion sur la"
            " valeur morale de la fiction.",
        ),
        (
            "CNEL Lettres",
            "Sciences sociales — crise sanitaire ou interdépendances",
            "https://www.ens.psl.eu/sites/default/files/sc.sociales-ecrit-cnel2021.pdf",
            None,
            "Un seul sujet d’épreuve avec deux pistes au choix. La seconde part d’un "
            "texte de Norbert Elias et demande de discuter le projet de recherche.",
        ),
    )
]
