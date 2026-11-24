"""Sujets de la sélection internationale Lettres 2026 reproduits par les jurys de l’ENS-PSL."""

from ..banques import EpreuveExterne

_PDF = "https://www.ens.psl.eu/sites/default/files"
_ECONOMIE = "rapport_sil_economie_2026.pdf"

EPREUVES = []

for matiere, rapport, page, sujet in (
    (
        "Économie — choix résidentiels",
        _ECONOMIE,
        2,
        "Choix résidentiels et inégalités sociales et économiques.",
    ),
    (
        "Économie — méthodes de machine learning",
        _ECONOMIE,
        2,
        "Le recours aux méthodes de machine learning améliore-t-il nécessairement "
        "la crédibilité des résultats en économie empirique ?",
    ),
    (
        "Économie — prévisions économiques",
        _ECONOMIE,
        2,
        "À quoi servent les prévisions économiques ?",
    ),
    (
        "Économie — parcours scolaires (oral)",
        _ECONOMIE,
        2,
        "Environnement social et contraintes économiques dans les décisions et "
        "les résultats scolaires.",
    ),
    (
        "Économie — évaluation des politiques publiques (oral)",
        _ECONOMIE,
        2,
        "Apports de la révolution de la crédibilité à l’évaluation des politiques publiques.",
    ),
    (
        "Économie — données et modèles (oral)",
        _ECONOMIE,
        2,
        "Données et modèles en prévision économique.",
    ),
    (
        "Sciences sociales",
        "rapport_de_jury_sil2026_departement_de_sciences_sociales.pdf",
        4,
        "Quelle place donner à l’historicisation de son objet dans une recherche "
        "en sciences sociales ?",
    ),
    (
        "Études classiques",
        "sil2026_rapport_ecrit_etudes_classiques.pdf",
        2,
        "Qu'est-ce que l'étude du grec et du latin apporte à votre formation "
        "intellectuelle, à votre culture générale et à votre compréhension du "
        "monde ?",
    ),
    (
        "Études classiques (oral)",
        "rapport_oral_etudes_classiques_dsa_sil_2026.pdf",
        1,
        "pratique de l’éloge funèbre à Athènes et à Rome, lecture comparative",
    ),
):
    document = f"{_PDF}/{rapport}"
    EPREUVES.append(
        EpreuveExterne(
            "ENS-PSL",
            "Sélection internationale Lettres",
            matiere,
            2026,
            f"{document}#page={page}",
            document,
            sujet_provenance=f"Intitulé donné par le jury. {sujet}",
        )
    )
