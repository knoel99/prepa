"""Sujets de l’ENS-PSL retrouvés dans les archives du Web pour la session 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Études cognitives — schéma corporel et image du corps (oral)",
        2019,
        "https://web.archive.org/web/20240806103228id_/https://www.ens.psl.eu/sites/default/files/cogsci_sujet_oral_sil_2019.pdf",
        sujet_provenance=(
            "Huit questions en français et en anglais sur les modèles du schéma corporel "
            "et les hallucinations étudiées par V. Pitron et F. de Vignemont. Fac-similé "
            "du document de l’ENS conservé par Internet Archive."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Article distribué avec le questionnaire",
                "https://www.ens.psl.eu/sites/default/files/pitron2017.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Littérature — Annie Ernaux et Les Années (oral)",
        2019,
        "https://web.archive.org/web/20240802114152id_/https://www.ens.psl.eu/sites/default/files/litterature-oral-sil2019-4.pdf",
        sujet_provenance=(
            "Quatrième oral. Commentaire de vingt minutes sur le passage des Années "
            "consacré aux jeunes ménages des années 1960, suivi d’un entretien. Fac-similé "
            "du document de l’ENS conservé par Internet Archive."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Histoire et philosophie du droit — le droit du travail",
        2019,
        "https://web.archive.org/web/20240802190933id_/https://www.ens.psl.eu/sites/default/files/droit-ecrit-sil2019.pdf",
        sujet_provenance=(
            "Quatre questions sur l’histoire, la philosophie et la réversibilité du droit "
            "du travail et sur le droit international du travail. Fac-similé du document "
            "de l’ENS conservé par Internet Archive."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Histoire et philosophie du droit — l’interprétation selon Hans Kelsen (oral)",
        2019,
        "https://web.archive.org/web/20240802144158id_/https://www.ens.psl.eu/sites/default/files/droit.pdf",
        sujet_provenance=(
            "Commentaire d’un passage de la Théorie pure du droit distinguant "
            "l’interprétation par les organes juridiques et par la science juridique. "
            "Fac-similé du document de l’ENS conservé par Internet Archive."
        ),
    ),
]
