"""Écrits de la banque Agro-Véto utilisés pour le concours X BIO, session 2024."""

from ..banques import DocumentComplementaire, EpreuveExterne

_ARCHIVES = "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10"

EPREUVES = [
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Anglais",
        2024,
        f"{_ARCHIVES}/bcpst_0924_sp.pdf",
        f"{_ARCHIVES}/rapport_anglais_bcpst-2024.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Biologie",
        2024,
        f"{_ARCHIVES}/bcpst_0124_sp.pdf",
        f"{_ARCHIVES}/synthese_2024_bcpst.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Humanités",
        2024,
        f"{_ARCHIVES}/sujet-a-bcpst-humanites-session-2024.pdf",
        f"{_ARCHIVES}/rapport-cpge-bcpst-humanites-session-2024.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Maths",
        2024,
        f"{_ARCHIVES}/bcpst_0424_sp.pdf",
        f"{_ARCHIVES}/math_calcul_raisonnement_rapport_2024_relu_le.pdf",
        sujet_provenance=(
            "Le cahier porte le titre « Méthodes de calcul et raisonnement ». Pour le "
            "concours X BIO 2024, cette épreuve compte pour 8."
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Modélisation mathématique et informatique",
        2024,
        f"{_ARCHIVES}/bcpst_0224_sp.pdf",
        f"{_ARCHIVES}/rapportmmi2024_relu_le.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
        documents_complementaires=(
            DocumentComplementaire(
                "rapport",
                "Corrigé de modélisation publié par le jury",
                f"{_ARCHIVES}/corrigemmi2024.pdf",
            ),
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique",
        2024,
        f"{_ARCHIVES}/bcpst_0824_sp.pdf",
        f"{_ARCHIVES}/rapport_de_jury_epreuve_physique_bcpst_2024.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "SVT",
        2024,
        f"{_ARCHIVES}/sujet-a-bcpst-svt-session-2024_0.pdf",
        f"{_ARCHIVES}/rapport-cpge-bcpst-svt-epreuve-sur-support-de-documents-session-2024_0.pdf",
        sujet_provenance="Pour le concours X BIO 2024, cette épreuve compte pour 4.",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Annexe de biologie",
                f"{_ARCHIVES}/bcpst_0624_sp_a3_sv_0.pdf",
            ),
            DocumentComplementaire(
                "sujet",
                "Annexe de géologie",
                f"{_ARCHIVES}/bcpst_0624_sp_a3_st_0.pdf",
            ),
        ),
    ),
]
