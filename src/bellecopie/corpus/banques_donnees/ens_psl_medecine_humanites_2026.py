"""Concours Médecine-Humanités de l’ENS-PSL en 2026."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "La sobriété en médecine",
        2026,
        "https://medecine-humanites.ens.psl.eu/wp-content/uploads/2026/09/sujet-sobriete-en-medecine-2026_mis_en_forme.pdf",
        "https://medecine-humanites.ens.psl.eu/wp-content/uploads/2026/09/CR-jury-2026-1-1.pdf",
        sujet_provenance=(
            "Le rapport confirme que tous les candidats ont composé sur ce seul dossier en "
            "trois heures. Il identifie le texte de l’Académie nationale de médecine, "
            "l’extrait de Knock et l’œuvre de Jeanne Susplugas."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Fac-similé du sujet dans le lecteur public",
                "https://docs.google.com/viewerng/viewer?embedded=true&url=https://medecine-humanites.ens.psl.eu/wp-content/uploads/2026/09/sujet-sobriete-en-medecine-2026_mis_en_forme.pdf",
            ),
            DocumentComplementaire(
                "rapport",
                "Fac-similé du rapport dans le lecteur public",
                "https://docs.google.com/viewerng/viewer?embedded=true&url=https://medecine-humanites.ens.psl.eu/wp-content/uploads/2026/09/CR-jury-2026-1-1.pdf",
            ),
        ),
    ),
]
