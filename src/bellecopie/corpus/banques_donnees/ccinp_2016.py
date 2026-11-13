"""CCINP (ex-CCP), session 2016 : 26 épreuves écrites, 22 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2016, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2016/MP-Math1%20(1).pdf", "MP/2016/mp_rapport_ecrit_maths1%20(1).pdf"),
    _e("MP", "Maths 2", "MP/2016/MP-Math2.pdf", "MP/2016/mp_rapport_ecrit_maths2.pdf"),
    _e("MP", "Physique", "MP/2016/MP-Phys.pdf", "MP/2016/mp_rapport_ecrit_physique.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2016/MP-Phys_Chim.pdf",
        "MP/2016/mp_rapport_ecrit_physique_chimie.pdf",
    ),
    _e("MP", "Informatique", "MP/2016/MP-Info.pdf", "MP/2016/mp_rapport_ecrit_info.pdf"),
    _e(
        "MP",
        "Sciences industrielles",
        "MP/2016/MP-SI.pdf",
        "MP/2016/mp_rapport_ecrit_science_industrielle.pdf",
    ),
    # page 1 sans en-tête de session (lien de la page de la session).
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2016/CCP2016_FR-PH.pdf",
        "Francais-Philo/2016/francais_philosophie%20(1).pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Anglais",
        "Langues/2016/CCP_2016_-_LVA-Anglais.pdf",
        "Langues/2016/LV_ecrit_2016.pdf",
    ),
    _e("PC", "Maths", "PC/2016/PC-Math.pdf", "PC/2016/pc_rapport_ecrit_maths.pdf"),
    _e("PC", "Physique", "PC/2016/PC-Phys.pdf", "PC/2016/pc_rapport_ecrit_physique.pdf"),
    _e("PC", "Chimie", "PC/2016/PC-Chimie.pdf", "PC/2016/pc_rapport_ecrit_chimie%20(1).pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2016/PC-Modelisation.pdf",
        "PC/2016/pc_rapport_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Maths", "PSI/2016/PSI-Math%20(1).pdf", "PSI/2016/psi_ecrit_math.pdf"),
    _e(
        "PSI",
        "Physique-chimie",
        "PSI/2016/PSI-Phys_Chimie.pdf",
        "PSI/2016/psi_ecrit_physique_chimie.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "PSI/2016/PSI-Modelisation.pdf",
        "PSI/2016/psi_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Informatique", "PSI/2016/PSI-Informatique.pdf", "PSI/2016/psi_ecrit_info.pdf"),
    _e("PSI", "Sciences industrielles", "PSI/2016/PSI-SI.pdf", "PSI/2016/psi_ecrit_si%20(1).pdf"),
    _e("TSI", "Maths", "TSI/2016/TSI-Math%20(1).pdf", "TSI/2016/Math.pdf"),
    _e("TSI", "Physique-chimie", "TSI/2016/TSI-Phys-Chimie.pdf", "TSI/2016/physique_chimie.pdf"),
    _e("TSI", "Modélisation", "TSI/2016/TSI-Modelisation.pdf", "TSI/2016/modelisation.pdf"),
    _e("TSI", "Informatique", "TSI/2016/TSI-Info.pdf", "TSI/2016/informatique.pdf"),
    _e("TSI", "Sciences industrielles", "TSI/2016/TSI-SI.pdf", "TSI/2016/sii%20(1).pdf"),
    _e("TPC", "Maths", "TPC/2016/TPC_maths%20(1).pdf", None),  # rapport absent
    _e("TPC", "Physique", "TPC/2016/TPC_physique.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2016/TPC_chimie.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "TPC/2016/TPC_modelisation.pdf",
        None,
    ),  # rapport absent
]
