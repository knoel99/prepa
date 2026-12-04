"""Écrits du cycle master en mathématiques du 18 mars 2022."""

from ..banques import DocumentComplementaire, EpreuveExterne

_CALENDRIER = DocumentComplementaire(
    "sujet",
    "Horaires des deux écrits de mathématiques, page 2",
    "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/Reglements/2022_Modalites_d_inscription_CCM.pdf#page=2",
)

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Cycle master mathématiques",
        "Français et culture générale",
        2022,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2022_Sujet_Ecrit_2A_Maths_Francais.pdf",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2022_Rapport_Ecrit_2A_Math%C3%A9matiques_Fran%C3%A7ais.pdf",
        modalite="écrit",
        lien_seulement=True,
        sujet_provenance=(
            "La garde nomme Paris-Saclay. L’écrit d’admission du matin porte sur le texte "
            "« À l’école de l’homme neuronal ? ». La dernière page demande un résumé de "
            "250 mots et propose deux commentaires au choix."
        ),
        documents_complementaires=(_CALENDRIER,),
    ),
    EpreuveExterne(
        "ENS",
        "Cycle master mathématiques",
        "Mathématiques",
        2022,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_2C/2C_Math/2022_Sujet_Ecrit_2A_Maths_Maths.pdf",
        modalite="écrit",
        lien_seulement=True,
        sujet_provenance=(
            "Le sujet de cinq heures comporte deux problèmes indépendants, pondérés à parts "
            "égales. La garde nomme Paris-Saclay. Le département de mathématiques de Rennes "
            "répertorie ce feuillet dans ses annales de 2022."
        ),
        documents_complementaires=(
            _CALENDRIER,
            DocumentComplementaire(
                "sujet",
                "Exemplaire du département de mathématiques de l’ENS Rennes",
                "https://math.ens-rennes.fr/medias/fichier/c2a-2022-maths_1728501193850-pdf?ID_FICHE=134464&INLINE=FALSE",
            ),
        ),
    ),
]
