"""CCINP (ex-CCP), session 2018 : 22 épreuves écrites, 21 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
Écartées, sujet introuvable : TPC Physique : sujet de 2019 lié ; TPC Modélisation de systèmes
physiques ou chimiques : sujet de 2019 lié ; TPC Chimie : sujet de 2019 lié.
(la page de la banque lie pour 2018 les sujets « SESSION 2019 »).
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2018, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2018/MP-Math1.pdf", "MP/2018/mp_rapport_ecrit_maths1.pdf"),
    _e("MP", "Maths 2", "MP/2018/MP-Math2.pdf", "MP/2018/mp_rapport_ecrit_maths2.pdf"),
    _e("MP", "Physique", "MP/2018/MP-Phys.pdf", "MP/2018/mp_rapport_ecrit_physique.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2018/MP-Phys_Chim.pdf",
        "MP/2018/mp_rapport_ecrit_physique_chimie.pdf",
    ),
    _e("MP", "Informatique", "MP/2018/MP-Info.pdf", "MP/2018/mp_rapport_ecrit_info.pdf"),
    _e(
        "MP",
        "Sciences industrielles",
        "MP/2018/MP-SI.pdf",
        "MP/2018/mp_rapport_ecrit_science_industrielle.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2018/Francais-Philosophie%20sujet.pdf",
        "Francais-Philo/2018/francais_philosophie.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Anglais",
        "Langues/2018/LVA-Anglais%20sujet.pdf",
        "Langues/2018/LV_ecrit_2018.pdf",
    ),
    _e("PC", "Maths", "PC/2018/PC-Math.pdf", "PC/2018/pc_rapport_ecrit_maths.pdf"),
    _e("PC", "Physique", "PC/2018/PC-Phys.pdf", "PC/2018/pc_rapport_ecrit_physique.pdf"),
    _e("PC", "Chimie", "PC/2018/PC-Chimie.pdf", "PC/2018/pc_rapport_ecrit_chimie.pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2018/PC-Modelisation.pdf",
        "PC/2018/pc_rapport_ecrit_modelisation.pdf",
    ),
    _e("PSI", "Maths", "PSI/2018/PSI-Math.pdf", "PSI/2018/psi_ecrit_math.pdf"),
    _e(
        "PSI",
        "Physique-chimie",
        "PSI/2018/PSI-Phys_Chimie.pdf",
        "PSI/2018/psi_ecrit_physique_chimie.pdf",
    ),
    _e("PSI", "Informatique", "PSI/2018/PSI-Informatique.pdf", "PSI/2018/psi_ecrit_info.pdf"),
    _e("PSI", "Sciences industrielles", "PSI/2018/PSI-SI.pdf", "PSI/2018/psi_ecrit_si.pdf"),
    _e("TSI", "Maths", "TSI/2018/TSI-Math.pdf", "TSI/2018/Math.pdf"),
    _e("TSI", "Physique-chimie", "TSI/2018/TSI-Phys-Chimie.pdf", "TSI/2018/physique_chimie.pdf"),
    _e("TSI", "Modélisation", "TSI/2018/TSI-Modelisation.pdf", "TSI/2018/modelisation.pdf"),
    _e("TSI", "Informatique", "TSI/2018/TSI-Info.pdf", "TSI/2018/informatique.pdf"),
    _e("TSI", "Sciences industrielles", "TSI/2018/TSI-SI.pdf", "TSI/2018/sii.pdf"),
    _e("TPC", "Maths", "TPC/2018/TPC_maths.pdf", None),  # rapport absent
]
