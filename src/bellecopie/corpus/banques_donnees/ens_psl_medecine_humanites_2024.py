"""Concours Médecine-Humanités de l’ENS-PSL en 2024."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "L’ambivalence des sciences biomédicales",
        2024,
        "https://medecine-humanites.ens.psl.eu/wp-content/uploads/2024/07/Sujet_1_Ambivalence-de-la-science-2024-2025.pdf",
        "https://web.archive.org/web/20250211202642id_/https://medecine-humanites.ens.fr/wp-content/uploads/2024/11/CR-Jury-MH_ED_final-2024_2.pdf",
        sujet_provenance=(
            "La garde présente le dossier sous ce titre. Le rapport parle des « ambivalences "
            "de la science » et confirme un sujet unique."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Fac-similé du sujet dans le lecteur public",
                "https://docs.google.com/viewerng/viewer?embedded=true&url=https://medecine-humanites.ens.psl.eu/wp-content/uploads/2024/07/Sujet_1_Ambivalence-de-la-science-2024-2025.pdf",
            ),
        ),
    ),
]
