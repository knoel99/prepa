"""CCINP (ex-CCP), session 2015 : 26 épreuves écrites, 22 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2015, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2015/MP-Math1.pdf", "MP/2015/mp_rapport_ecrit_maths1.pdf"),
    _e("MP", "Maths 2", "MP/2015/MP-Math2.pdf", "MP/2015/mp_rapport_ecrit_maths2.pdf"),
    _e("MP", "Physique", "MP/2015/MP-Phys.pdf", "MP/2015/mp_rapport_ecrit_physique.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2015/MP-Phys_Chim.pdf",
        "MP/2015/mp_rapport_ecrit_physique_chimie.pdf",
    ),
    _e("MP", "Informatique", "MP/2015/MP-Info.pdf", "MP/2015/mp_rapport_ecrit_info.pdf"),
    _e(
        "MP",
        "Sciences industrielles",
        "MP/2015/MP-SI.pdf",
        "MP/2015/mp_rapport_ecrit_science_industrielle.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2015/Francais-Philosophie.pdf",
        "Francais-Philo/2015/francais_philosophie%20rapport.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Anglais",
        "Langues/2015/LVA-Anglais.pdf",
        "Langues/2015/LV_ecrit_2015%20rapport.pdf",
    ),
    _e("PC", "Maths", "PC/2015/PC-Math.pdf", "PC/2015/pc_rapport_ecrit_maths.pdf"),
    _e("PC", "Physique", "PC/2015/PC-Phys.pdf", "PC/2015/pc_rapport_ecrit_physique.pdf"),
    _e("PC", "Chimie", "PC/2015/PC-Chimie.pdf", "PC/2015/pc_rapport_ecrit_chimie.pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2015/PC-Modelisation.pdf",
        "PC/2015/pc_rapport_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Maths", "PSI/2015/PSI-Math.pdf", "PSI/2015/psi_ecrit_math_rapport.pdf"),
    _e(
        "PSI",
        "Physique-chimie",
        "PSI/2015/PSI-Phys_Chimie.pdf",
        "PSI/2015/psi_ecrit_physique_chimie%20rapport.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "PSI/2015/PSI-Modelisation.pdf",
        "PSI/2015/psi_ecrit_modelisation%20rapport.pdf",
    ),
    _e(
        "PSI",
        "Informatique",
        "PSI/2015/PSI-Informatique.pdf",
        "PSI/2015/psi_ecrit_info_rapport.pdf",
    ),
    _e(
        "PSI",
        "Sciences industrielles",
        "PSI/2015/PSI-SI.pdf",
        "PSI/2015/psi_ecrit_si_%20rapport.pdf",
    ),
    _e("TSI", "Maths", "TSI/2015/TSI-Math.pdf", "TSI/2015/Math_rapport_ecrit.pdf"),
    _e(
        "TSI",
        "Physique-chimie",
        "TSI/2015/TSI-Phys-Chimie.pdf",
        "TSI/2015/physique_chimie_rapport%20ecrit.pdf",
    ),
    _e(
        "TSI",
        "Modélisation",
        "TSI/2015/TSI-Modelisation.pdf",
        "TSI/2015/modelisation_rapport%20ecrit.pdf",
    ),
    _e("TSI", "Informatique", "TSI/2015/TSI-Info.pdf", "TSI/2015/informatique_rapport%20ecrit.pdf"),
    _e("TSI", "Sciences industrielles", "TSI/2015/TSI-SI.pdf", "TSI/2015/sii_rapport%20ecrit.pdf"),
    _e("TPC", "Maths", "TPC/2015/TPC_maths.pdf", None),  # rapport absent
    _e("TPC", "Physique", "TPC/2015/TPC_physique.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2015/TPC_chimie.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "TPC/2015/TPC_modelisation.pdf",
        None,
    ),  # rapport absent
]
