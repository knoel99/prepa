"""CCINP (ex-CCP), session 2017 : 24 épreuves écrites, 20 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
Écartées, sujet introuvable : MP-PC-PSI-TPC-TSI Français-philosophie : la page de la banque lie
le sujet 2016 (CCP2016_FR-PH.pdf).
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2017, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2017/MP-Math1.pdf", "MP/2017/mp_rapport_ecrit_maths1.pdf"),
    _e("MP", "Maths 2", "MP/2017/MP-Math2.pdf", "MP/2017/mp_rapport_ecrit_maths2.pdf"),
    _e("MP", "Physique", "MP/2017/MP-Phys.pdf", "MP/2017/mp_rapport_ecrit_physique.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2017/MP-Phys_Chim.pdf",
        "MP/2017/mp_rapport_ecrit_physique_chimie.pdf",
    ),
    _e("MP", "Informatique", "MP/2017/MP-Info.pdf", None),  # rapport absent
    _e(
        "MP",
        "Sciences industrielles",
        "MP/2017/MP-SI.pdf",
        "MP/2017/mp_rapport_ecrit_science_industrielle.pdf",
    ),
    # page 1 sans en-tête de session (lien de la page de la session).
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Anglais",
        "Langues/2017/ccp_anglais_lva_2017.pdf",
        "Langues/2017/LV_ecrit_2017.pdf",
    ),
    _e("PC", "Maths", "PC/2017/PC-Math%20(1).pdf", "PC/2017/pc_rapport_ecrit_maths.pdf"),
    _e("PC", "Physique", "PC/2017/PC-Phys.pdf", "PC/2017/pc_rapport_ecrit_physique.pdf"),
    _e("PC", "Chimie", "PC/2017/PC-Chimie.pdf", "PC/2017/pc_rapport_ecrit_chimie.pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2017/PC-Modelisation.pdf",
        "PC/2017/pc_rapport_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Maths", "PSI/2017/PSI-Math.pdf", "PSI/2017/psi_ecrit_math.pdf"),
    _e(
        "PSI",
        "Physique-chimie",
        "PSI/2017/PSI-Phys_Chimie.pdf",
        "PSI/2017/psi_ecrit_physique_chimie.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "PSI/2017/PSI-Modelisation%20bd.pdf",
        "PSI/2017/psi_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Informatique", "PSI/2017/PSI-Informatique.pdf", "PSI/2017/psi_ecrit_info.pdf"),
    _e("PSI", "Sciences industrielles", "PSI/2017/PSI-SI.pdf", "PSI/2017/psi_ecrit_si.pdf"),
    _e("TSI", "Maths", "TSI/2017/TSI-Math.pdf", "TSI/2017/Math.pdf"),
    _e("TSI", "Physique-chimie", "TSI/2017/TSI-Phys-Chimie.pdf", "TSI/2017/physique_chimie.pdf"),
    _e("TSI", "Modélisation", "TSI/2017/TSI-Modelisation.pdf", "TSI/2017/modelisation.pdf"),
    _e("TSI", "Informatique", "TSI/2017/TSI-Info.pdf", "TSI/2017/informatique.pdf"),
    _e("TSI", "Sciences industrielles", "TSI/2017/TSI-SI_bd.pdf", "TSI/2017/sii.pdf"),
    _e("TPC", "Physique", "TPC/2017/TPC_physique.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2017/TPC_chimie.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "TPC/2017/TPC_modelisation.pdf",
        None,
    ),  # rapport absent
]
