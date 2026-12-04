"""Archives publiques du concours ENS, session 1826."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Sections des lettres et des sciences",
        "Développement français — le vrai courage",
        1826,
        "https://ife.ens-lyon.fr/publications/edition-electronique/histoire-education/INRP_RH046_5.pdf#page=6",
        None,
        sujet_provenance=(
            "Maxime nationale transcrite par Pierre Albertini, Histoire de l’éducation, n° "
            "46, mai 1990, p. 140, d’après les Archives nationales, F/17/4172. L’étude "
            "signale une modification locale à Poitiers."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "Sections des lettres et des sciences",
        "Philosophie — la morale et la conservation physique",
        1826,
        "https://ife.ens-lyon.fr/publications/edition-electronique/histoire-education/INRP_RH046_5.pdf#page=5",
        None,
        sujet_provenance=(
            "Intitulé relevé p. 139 dans l’étude de Pierre Albertini, Histoire de "
            "l’éducation, n° 46, mai 1990. Changement local signalé à Nancy, p. 140."
        ),
    ),
]
