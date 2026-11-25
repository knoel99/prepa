"""Écrits de la banque Agro-Véto utilisés pour le concours X BIO, session 2023."""

from ..banques import DocumentComplementaire, EpreuveExterne

_ARCHIVES = "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10"

EPREUVES = [
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Anglais",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0923_anglais.pdf",
        f"{_ARCHIVES}/rapport_anglais_bcpst_2023_le.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Biologie",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0123_biosynthese-1.pdf",
        f"{_ARCHIVES}/rapport_a-bcpst_bio_epreuve_de_synthese_2023vr_le.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Chimie",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0323_chimie_1.pdf",
        f"{_ARCHIVES}/rapport_chimie_2023_le_1.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 2.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Humanités",
        2023,
        f"{_ARCHIVES}/sujet-a-bcpst-humanites-session-2023.pdf",
        f"{_ARCHIVES}/rapport-a-bcpst-humanites-2023.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Maths",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0423_mcr.pdf",
        f"{_ARCHIVES}/rapport2023_mullaert_le.pdf",
        sujet_provenance=(
            "Le cahier porte le titre « Méthodes de calcul et raisonnement ». Pour le "
            "concours X BIO 2023, cette épreuve compte pour 8."
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Modélisation mathématique et informatique",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0223_mmi-1.pdf",
        f"{_ARCHIVES}/mmi_2023_rapport_le.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique",
        2023,
        f"{_ARCHIVES}/abcpst_sp_0823_physique.pdf",
        f"{_ARCHIVES}/rapport_de_jury_epreuve_physique_bcpst_2023_v3_le1.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 2.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "SVT",
        2023,
        f"{_ARCHIVES}/sujet-a-bcpst-svt-session-2023_0.pdf",
        f"{_ARCHIVES}/rapport-svt-epreuve-sur-support-de-documents-abcpst-session-2023_0.pdf",
        sujet_provenance="Pour le concours X BIO 2023, cette épreuve compte pour 4.",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Annexe du sujet de SVT",
                f"{_ARCHIVES}/sujet-a-bcpst-svt-annexe-session-2023_0.pdf",
            ),
        ),
    ),
]
