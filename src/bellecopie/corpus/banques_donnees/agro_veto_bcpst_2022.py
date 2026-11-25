"""Écrits de la banque Agro-Véto utilisés pour le concours X BIO, session 2022."""

from ..banques import DocumentComplementaire, EpreuveExterne

_ARCHIVES = "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10"

EPREUVES = [
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Anglais",
        2022,
        f"{_ARCHIVES}/a-bcpst_lvo-anglais_sp.pdf",
        f"{_ARCHIVES}/rapport_a-bcpst_anglais_2022.pdf",
        sujet_provenance="Pour le concours X BIO 2022, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Biologie",
        2022,
        f"{_ARCHIVES}/biologie_epreuve_synthese_2022.pdf",
        f"{_ARCHIVES}/rapport_a-bcpst_bio_epreuve_de_synthese_2022.docx.pdf",
        sujet_provenance="Pour le concours X BIO 2022, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Composition de français",
        2022,
        "https://egpc.fr/pdf/9463/agro-veto-2022-composition-de-francais-enonce-9463.pdf",
        sujet_provenance=(
            "Fac-similé du cahier officiel 0722 conservé par EGPC. Pour le concours X BIO "
            "2022, cette épreuve compte pour 4."
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Maths",
        2022,
        f"{_ARCHIVES}/sujet2022.pdf",
        f"{_ARCHIVES}/rapport2022_math_mullaert.pdf",
        sujet_provenance=(
            "Le cahier porte le titre « Méthodes de calcul et raisonnement ». Le rapport "
            "porte « SESSION 2021 » sur la garde. Les deux exercices commentés correspondent "
            "au cahier 0422. Pour le concours X BIO 2022, cette épreuve compte pour 8."
        ),
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Modélisation mathématique et informatique",
        2022,
        f"{_ARCHIVES}/mmi_2022.pdf",
        sujet_provenance="Pour le concours X BIO 2022, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique-chimie, résolution de problème",
        2022,
        f"{_ARCHIVES}/bcpst_rdp_chimie_2022-2_1.pdf",
        f"{_ARCHIVES}/rapport_a-bcpst_physique-chimie_resolution_de_probleme_2022_1.pdf",
        sujet_provenance="Pour le concours X BIO 2022, cette épreuve compte pour 4.",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "SVT",
        2022,
        f"{_ARCHIVES}/sujet-a-bcpst-svt-docs-biologie-session-2022_0.pdf",
        f"{_ARCHIVES}/rapport-a-bcpst-svt-epreuve-sur-support-de-documents-2022_0.pdf",
        sujet_provenance=(
            "Le premier lien ouvre le cahier de biologie. Le cahier de géologie et les deux "
            "annexes complètent la même épreuve. Pour le concours X BIO 2022, cette épreuve "
            "compte pour 4."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Cahier de géologie",
                f"{_ARCHIVES}/sujet-a-bcpst-svt-docs-geologie-session-2022_0.pdf",
            ),
            DocumentComplementaire(
                "sujet",
                "Annexe de biologie",
                f"{_ARCHIVES}/sujet-a-bcpst-svt-docs-annexe-de-biologie-session-2022_0.pdf",
            ),
            DocumentComplementaire(
                "sujet",
                "Annexe de géologie",
                f"{_ARCHIVES}/sujet-a-bcpst-svt-docs-annexe-de-geologie-session-2022_0.pdf",
            ),
        ),
    ),
]
