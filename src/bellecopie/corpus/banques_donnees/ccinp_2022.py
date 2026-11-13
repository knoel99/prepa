"""CCINP (ex-CCP), session 2022 : 26 épreuves écrites, 22 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2022, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "2022/MP/MP1Maths1.pdf", "2022/MP/RapportMP_ECRIT_MATHS_1_2022.pdf"),
    _e("MP", "Maths 2", "2022/MP/MP3Maths%202.pdf", "2022/MP/RapportMP_ECRIT_MATHS_2_2022.pdf"),
    _e("MP", "Physique", "2022/MP/MP5Physique.pdf", "2022/MP/MP_ECRIT_PHYSIQUE_2022.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "2022/MP/MP2Physique-Chimie.pdf",
        "2022/MP/MP_ECRIT_PHYSIQUE-CHIMIE_2022.pdf",
    ),
    _e(
        "MP",
        "Informatique",
        "2022/MP/MP7Informatique.pdf",
        "2022/MP/RapportMP_ECRIT_INFORMATIQUE_2022.pdf",
    ),
    _e("MP", "Sciences industrielles", "2022/MP/MP7SI.pdf", "2022/MP/MP_ECRIT_SI_2022.pdf"),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "2022/Communes/FP4.pdf",
        "2022/Communes/Rapport_FrPh_22.pdf",
    ),
    _e(
        "MP-PC-PSI-TPC-TSI",
        "Anglais",
        "2022/Communes/LVA6Anglais.pdf",
        "2022/Communes/LV_ECRIT_2022-V2.pdf",
    ),
    _e("PC", "Maths", "2022/PC/PC1Maths.pdf", "2022/PC/RAPPORT_MATHEMATIQUES_2022.pdf"),
    _e("PC", "Physique", "2022/PC/PC2Physique.pdf", "2022/PC/RAPPORT_PHYSIQUE_2022.pdf"),
    _e("PC", "Chimie", "2022/PC/PC3Chimie.pdf", "2022/PC/RAPPORT_ECRIT_CHIMIE_2022.pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "2022/PC/PC5Modelisation.pdf",
        "2022/PC/RAPPORT_MODELISATION%202022.pdf",
    ),
    _e(
        "PSI",
        "Maths",
        "2022/PSI/PSI1Maths.pdf",
        "2022/PSI/rapport_ecrits%20PSI_2022%20Mathematiques.pdf",
    ),
    _e(
        "PSI",
        "Physique-chimie",
        "2022/PSI/PSI2Physique-Chimie.pdf",
        "2022/PSI/rapport_ecrits%20PSI_2022%20Physique-Chimie.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "2022/PSI/PSI3Modelisation.pdf",
        "2022/PSI/rapport_ecrits%20PSI_2022%20Modelisation.pdf",
    ),
    _e(
        "PSI",
        "Informatique",
        "2022/PSI/PSI5Informatique.pdf",
        "2022/PSI/rapport_ecrits%20PSI_2022%20Informatique.pdf",
    ),
    _e(
        "PSI",
        "Sciences industrielles",
        "2022/PSI/PSI7SI.pdf",
        "2022/PSI/rapport_ecrits%20PSI_2022%20SII.pdf",
    ),
    _e(
        "TSI",
        "Maths",
        "2022/TSI/TSI1Maths.pdf",
        "2022/TSI/Rapport%20Ecrit_Math%C3%A9matiques_2022.pdf",
    ),
    _e(
        "TSI",
        "Physique-chimie",
        "2022/TSI/TSI2Physique%20Chimie.pdf",
        "2022/TSI/Rapport%20Ecrit%202022%20Physique-Chimie.pdf",
    ),
    _e(
        "TSI",
        "Modélisation",
        "2022/TSI/TSI3Modelisation.pdf",
        "2022/TSI/Rapport%20Ecrit%202022%20Mod%C3%A9lisation.pdf",
    ),
    _e(
        "TSI",
        "Informatique",
        "2022/TSI/TSI5Informatique.pdf",
        "2022/TSI/Rapport%20Ecrit%202022%20Informatique.pdf",
    ),
    _e(
        "TSI",
        "Sciences industrielles",
        "2022/TSI/TSI7SI.pdf",
        "2022/TSI/Rapport%20Ecrit_SII_2022.pdf",
    ),
    _e("TPC", "Maths", "2022/TPC/TPC1Maths.pdf", None),  # rapport absent
    _e("TPC", "Physique", "2022/TPC/TPC2Physique.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "2022/TPC/TPC3Chimie.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "2022/TPC/TPC5Modelisation.pdf",
        None,
    ),  # rapport absent
]
