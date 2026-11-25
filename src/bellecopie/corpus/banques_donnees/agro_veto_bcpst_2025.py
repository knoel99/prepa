"""Écrits de la banque Agro-Véto utilisés pour le concours X BIO, session 2025."""

from ..banques import DocumentComplementaire, EpreuveExterne

_ARCHIVES = "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10"

EPREUVES = [
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Anglais",
        2025,
        f"{_ARCHIVES}/bcpst_0925_sp.pdf",
        f"{_ARCHIVES}/0-rapport_anglais_bcpst-2025-vdef.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Biologie",
        2025,
        f"{_ARCHIVES}/bcpst_0125_sp.pdf",
        f"{_ARCHIVES}/rapport_cpge-bcpst_bio_epreuve_de_synthese_2025_vdef.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Humanités",
        2025,
        f"{_ARCHIVES}/sujet-cpge-bcpst-humanites-session-2025.pdf",
        f"{_ARCHIVES}/humanites-bcpst-2025-vdef.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Maths",
        2025,
        f"{_ARCHIVES}/bcpst_0425_sp.pdf",
        f"{_ARCHIVES}/rapport_bcpst_methodes_de_calcul_et_raisonnement_2025.pdf",
        sujet_provenance=(
            "Le cahier porte le titre « Méthodes de calcul et raisonnement ». Pour le "
            "concours X BIO 2025, cette épreuve compte pour 8."
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Modélisation mathématique et informatique",
        2025,
        f"{_ARCHIVES}/bcpst_0225_sp.pdf",
        f"{_ARCHIVES}/mmi_relu_le.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique",
        2025,
        f"{_ARCHIVES}/bcpst_0825_sp.pdf",
        f"{_ARCHIVES}/rapport_2025_a-bcpst_physique_vdf.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "SVT",
        2025,
        f"{_ARCHIVES}/sujet-cpge-bcpst-svt-session-2025_0.pdf",
        f"{_ARCHIVES}/rapport_epreuve_sur_document_2025_vdef-2_0.pdf",
        sujet_provenance="Pour le concours X BIO 2025, cette épreuve compte pour 4.",
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Annexe de biologie",
                f"{_ARCHIVES}/bcpst_0625_a3biol_0.pdf",
            ),
            DocumentComplementaire(
                "sujet",
                "Annexe de géologie",
                f"{_ARCHIVES}/bcpst_0625_a3geol_0.pdf",
            ),
        ),
    ),
]
