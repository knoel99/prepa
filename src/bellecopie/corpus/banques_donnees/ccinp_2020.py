"""CCINP (ex-CCP), session 2020 : 11 épreuves écrites, 0 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2020, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2019/Francais_philosophie_FP4.pdf",
        None,
    ),  # rapport absent
    _e(
        "MP-PC-PSI-TPC-TSI", "Anglais", "Langues/2019/LVA_anglais_LVA6AN.pdf", None
    ),  # rapport absent
    _e("TSI", "Maths", "TSI/2019/mathematiques_TSI1M.pdf", None),  # rapport absent
    _e("TSI", "Physique-chimie", "TSI/2019/physique_chimie_TSI2PC.pdf", None),  # rapport absent
    _e("TSI", "Modélisation", "TSI/2019/modelisation_TSI3MO.pdf", None),  # rapport absent
    _e("TSI", "Informatique", "TSI/2019/informatique_TSI5IN.pdf", None),  # rapport absent
    _e(
        "TSI", "Sciences industrielles", "TSI/2019/sciences_industrielles_TSI7SI.pdf", None
    ),  # rapport absent
    _e("TPC", "Maths", "TPC/2019/Math%C3%A9matiques_TPC1M.pdf", None),  # rapport absent
    _e("TPC", "Physique", "TPC/2019/Physique_TPC2P.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2019/Chimie_TPC3C.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "TPC/2019/Modelisation_TPC5MO.pdf",
        None,
    ),  # rapport absent
]
