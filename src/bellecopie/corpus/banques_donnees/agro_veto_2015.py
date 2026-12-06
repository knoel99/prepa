"""Écrits du concours Agro-Véto, session 2015.

Relevés le 2026-12-05 sur les pages d'épreuves écrites du Service des concours
agronomiques et vétérinaires (concours-agro-veto.fr). Les épreuves déjà
décrites ailleurs dans le registre ne sont pas reprises.
"""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Anglais",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_lvo_a_bcpst_2015.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_lve.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Composition de français",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/sujet-ecrit-composition-francaise-2015.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport-epreuve-composition-francaise-2015.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "LVF allemand, anglais, arabe",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_lvf_all-ang-ara.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "LVF espagnol, italien, portugais, russe",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_lvf_esp-it-po-ru.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Maths",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_math_meth_calc_et_raisonnement.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_methodes_calcul_raisonnement_def.pdf",
        sujet_provenance="Le cahier porte le titre « Méthodes de calcul et raisonnement ».",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Modélisation mathématique et informatique",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_preuve_modelisation_mathematique_et_informatique_2015.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport-epreuve_m_mmii.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique-chimie, analyse de documents scientifiques",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_projetbl2.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_physique_chimie_def.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "BCPST",
        "Physique-chimie, résolution de problème",
        2015,
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_sujet_15_0.pdf",
        "https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_2015_physique_chimie_def_1.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Algorithmique et informatique",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_pdf_algo_infor_a_tb_2015_0.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_epreuve_ecrite_algoritmique_et_informatique_tb_2015_0.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Anglais",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_lv_a_tb_2015-2_0.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_anglais_tb_ecrit_2015_0.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Biotechnologies",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_sujet_ecrit_biotechnologies_2015_a_tb_.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_biotechnologie_ecrit_a_tb2015.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Composition française",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_sujet_francais_tb_2015.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_epreuve_ecrite_francais_atb_2015.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Méthodes de calcul et raisonnement",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_math_a_tb_0.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_epreuve_ecrite_methodes_de_calcul_et_raisonnement-a_tb2015_0.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "Physique-chimie",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_sujet_ecrit_physique_chimie_2015_a_tb.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/pdf_rapport_epreuve_ecrite_physique-chime_a_tb_2015.pdf",
    ),
    EpreuveExterne(
        "Agro-Véto",
        "TB",
        "SVT",
        2015,
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/sujet-svt-cpge-tb-2015.pdf",
        "https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport-svt-cpge-tb-2015.pdf",
    ),
]
