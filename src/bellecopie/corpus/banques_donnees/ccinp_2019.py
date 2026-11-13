"""CCINP (ex-CCP), session 2019 : 25 épreuves écrites, 10 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2019, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2019/Maths1-19.pdf", "MP/2019/MP_ECRIT_MATHS1.pdf"),
    _e("MP", "Maths 2", "MP/2019/Maths2-19.pdf", "MP/2019/MP_ECRIT_MATHS2_2019.pdf"),
    _e("MP", "Physique", "MP/2019/Physique-19.pdf", "MP/2019/MP_ECRIT_PHYSIQUE.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2019/Physique-Chimie-19.pdf",
        "MP/2019/MP_ECRIT_PHYSIQUE_CHIMIE_2019.pdf",
    ),
    _e("MP", "Informatique", "MP/2019/Informatique-19.pdf", "MP/2019/MP_ECRIT_INFORMATIQUE.pdf"),
    _e("MP", "Sciences industrielles", "MP/2019/SI-19.pdf", "MP/2019/MP_ECRIT_SI.pdf"),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2019/Francais-2019.pdf",
        "Francais-Philo/2019/FR-PH-2019.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI", "Anglais", "Langues/2019/LVA%20Anglais%202019.pdf", None
    ),  # rapport absent
    _e("PC", "Maths", "PC/2019/Maths%2019.pdf", "PC/2019/PC_ECRIT_MATHS.pdf"),
    _e("PC", "Physique", "PC/2019/Physique%2019.pdf", "PC/2019/PC_ECRIT_PHYSIQUE_2019.pdf"),
    _e("PC", "Chimie", "PC/2019/Chimie%2019.pdf", None),  # rapport absent
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2019/Modelisation%2019.pdf",
        "PC/2019/PC_ECRIT_MODELISATION.pdf",
    ),
    _e("PSI", "Maths", "PSI/2019/Maths%2019.pdf", None),  # rapport absent
    _e("PSI", "Physique-chimie", "PSI/2019/Physique%20chimie%2019.pdf", None),  # rapport absent
    _e("PSI", "Informatique", "PSI/2019/Informatique%2019.pdf", None),  # rapport absent
    _e("PSI", "Sciences industrielles", "PSI/2019/SI%2019.pdf", None),  # rapport absent
    _e("TSI", "Maths", "TSI/2019/Maths%2019.pdf", None),  # rapport absent
    _e("TSI", "Physique-chimie", "TSI/2019/Physique%20Chimie%2019.pdf", None),  # rapport absent
    _e("TSI", "Modélisation", "TSI/2019/Modelisation%2019.pdf", None),  # rapport absent
    _e("TSI", "Informatique", "TSI/2019/Informatique%2019.pdf", None),  # rapport absent
    _e("TSI", "Sciences industrielles", "TSI/2019/SI%2019.pdf", None),  # rapport absent
    _e("TPC", "Maths", "TPC/2019/Maths%2019.pdf", None),  # rapport absent
    _e("TPC", "Physique", "TPC/2019/Physique%2019.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2019/Chimie%2019.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "TPC/2019/Modelisation%2019.pdf",
        None,
    ),  # rapport absent
]
