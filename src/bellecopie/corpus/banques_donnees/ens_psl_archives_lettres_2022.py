"""Archives des concours de l’ENS-PSL, session 2022."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2022, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "CNEL Lettres",
            "Histoire — l’opération historique",
            "https://www.ens.psl.eu/sites/default/files/histoire-cnel2022.pdf",
            "https://www.ens.psl.eu/sites/default/files/histoire-cnel2022-v2.pdf",
            "Commenter un passage d’Emmanuelle Tixier du Mesnil sur la construction des "
            "savoirs historiques.",
        ),
        (
            "CNEL Lettres",
            "Littérature — Éric Chevillard et le style",
            "https://www.ens.psl.eu/sites/default/files/litteratures-cnel-2022.pdf",
            "https://www.ens.psl.eu/sites/default/files/lila-cnel2022-rapport.pdf",
            "Deux questions sur Le Désordre Azerty, dont une réflexion personnelle sur la"
            " conception du style.",
        ),
    )
]
