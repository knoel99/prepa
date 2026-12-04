"""Sujets de l’ENS-PSL retrouvés dans les archives du Web pour la session 2018."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Études cognitives — l’autisme et la motivation sociale (oral)",
        2018,
        "https://web.archive.org/web/20201230063139id_/https://www.ens.psl.eu/sites/default/files/CogSci_sujet%20oral%20SIL%202018.pdf",
        sujet_provenance=(
            "Dix questions en français et en anglais sur la théorie de la motivation "
            "sociale de Chevallier et de ses coauteurs. Fac-similé du document de l’ENS "
            "conservé par Internet Archive."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Article distribué avec le questionnaire",
                "https://www.ens.psl.eu/sites/default/files/5-%20Chevallieretal2012SocialMotivationTICS.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Linguistique — la conjonction et les prédicats pluriels (oral)",
        2018,
        "https://web.archive.org/web/20201230063141id_/https://www.ens.psl.eu/sites/default/files/SIL_linguistique_epreuves_orale.pdf",
        sujet_provenance=(
            "Deux parties en français. Les questions portent sur les lectures des "
            "prédicats pluriels et sur la théorie de la réduction de la conjonction. "
            "Fac-similé du document de l’ENS conservé par Internet Archive."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Anthropologie — les frontières pour les sportifs internationaux (oral)",
        2018,
        "https://web.archive.org/web/20250601020554id_/https://www.ens.psl.eu/sites/default/files/SujetOral-Anthropo-SI2018.pdf",
        sujet_provenance=(
            "Extraits de Niko Besnier sur les circulations des sportifs, leur corps et la "
            "migration sportive. Fac-similé du document de l’ENS conservé par Internet "
            "Archive."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Littérature — Laclos et Les Liaisons dangereuses (oral)",
        2018,
        "https://web.archive.org/web/20201230063142id_/https://www.ens.psl.eu/sites/default/files/oral-SIL2018-litt.3.pdf",
        sujet_provenance=(
            "Troisième oral. Commentaire de la lettre CXXV, de Valmont à la marquise de "
            "Merteuil, puis entretien avec le jury. Fac-similé du document de l’ENS "
            "conservé par Internet Archive."
        ),
    ),
]
