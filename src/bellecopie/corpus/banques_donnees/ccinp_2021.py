"""CCINP (ex-CCP), session 2021 : 26 épreuves écrites, 0 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2021, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "2021/MP/MP1M1.pdf", None),  # rapport absent
    _e("MP", "Maths 2", "2021/MP/MP3M2.pdf", None),  # rapport absent
    # page 1 sans en-tête de session (lien de la page de la session).
    _e("MP", "Physique", "2021/MP/MP5P.pdf", None),  # rapport absent
    _e("MP", "Physique-chimie", "2021/MP/MP2PC.pdf", None),  # rapport absent
    _e("MP", "Informatique", "2021/MP/MP7IN.pdf", None),  # rapport absent
    _e("MP", "Sciences industrielles", "2021/MP/MP7SI.pdf", None),  # rapport absent
    _e(
        "MP-PC-PSI-TPC-TSI", "Français-philosophie", "2021/ep%20communes/FP4.pdf", None
    ),  # rapport absent
    # page 1 sans en-tête de session (lien de la page de la session).
    _e("MP-PC-PSI-TPC-TSI", "Anglais", "2021/ep%20communes/LVA6AN.pdf", None),  # rapport absent
    _e("PC", "Maths", "2021/PC/PC1M.pdf", None),  # rapport absent
    _e("PC", "Physique", "2021/PC/PC2P.pdf", None),  # rapport absent
    _e("PC", "Chimie", "2021/PC/PC3C.pdf", None),  # rapport absent
    _e(
        "PC", "Modélisation de systèmes physiques ou chimiques", "2021/PC/PC5MO.pdf", None
    ),  # rapport absent
    _e("PSI", "Maths", "2021/PSI/PSI1M.pdf", None),  # rapport absent
    _e("PSI", "Physique-chimie", "2021/PSI/PSI2PC.pdf", None),  # rapport absent
    _e(
        "PSI", "Modélisation et ingénierie numérique", "2021/PSI/PSI3MO.pdf", None
    ),  # rapport absent
    _e("PSI", "Informatique", "2021/PSI/PSI5IN.pdf", None),  # rapport absent
    _e("PSI", "Sciences industrielles", "2021/PSI/PSI7SI.pdf", None),  # rapport absent
    _e("TSI", "Maths", "2021/TSI/TSI1M.pdf", None),  # rapport absent
    # page 1 sans en-tête de session (lien de la page de la session).
    _e("TSI", "Physique-chimie", "2021/TSI/TSI2PC.pdf", None),  # rapport absent
    _e("TSI", "Modélisation", "2021/TSI/TSI3MO.pdf", None),  # rapport absent
    _e("TSI", "Informatique", "2021/TSI/TSI5IN.pdf", None),  # rapport absent
    _e("TSI", "Sciences industrielles", "2021/TSI/TSI7SI.pdf", None),  # rapport absent
    # page 1 sans en-tête de session (lien de la page de la session).
    _e("TPC", "Maths", "2021/TPC/TPC1M.pdf", None),  # rapport absent
    _e("TPC", "Physique", "2021/TPC/TPC2P.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "2021/TPC/TPC3C.pdf", None),  # rapport absent
    _e(
        "TPC", "Modélisation de systèmes physiques ou chimiques", "2021/TPC/TPC5MO.pdf", None
    ),  # rapport absent
]
