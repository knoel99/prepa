"""CCINP (ex-CCP), session 2024 : 32 épreuves écrites, 27 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2024, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "2024/MP/2024_MP1M1.pdf", "2024/MP/MP_ECRIT_Maths_1_2024.pdf"),
    _e("MP", "Maths 2", "2024/MP/2024_MP3M2.pdf", "2024/MP/MP_ECRIT_Maths_2_2024.pdf"),
    _e("MP", "Physique", "2024/MP/2024_MP5P.pdf", "2024/MP/MP_ECRIT_PHYSIQUE_2024.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "2024/MP/2024_MP2PC.pdf",
        "2024/MP/MP_ECRIT_PhysiqueChimie_2024.pdf",
    ),
    _e("MP", "Informatique", "2024/MP/2024_MP7IN.pdf", "2024/MP/MP_ECRIT_Informatique%202024.pdf"),
    _e("MP", "Sciences industrielles", "2024/MP/2024_MP7SI.pdf", "2024/MP/MP_ECRIT_SI_2024.pdf"),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "2024/ep%20com/2024_FP4.pdf",
        "2024/ep%20com/FP_Rapport%202024.pdf",
    ),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Anglais",
        "2024/ep%20com/2024_LVA6AN.pdf",
        "2024/ep%20com/LV_ECRIT_2024_30.09.pdf",
    ),
    _e("MPI", "Maths 1", "2024/MPI/2024_MPI1M1.pdf", "2024/MPI/MPI_ECRIT_Maths_1_2024.pdf"),
    _e("MPI", "Maths 2", "2024/MPI/2024_MPI3M2.pdf", "2024/MPI/MPI_ECRIT_Maths_2_2024.pdf"),
    _e(
        "MPI",
        "Physique-chimie",
        "2024/MPI/2024_MPI2PC.pdf",
        "2024/MPI/MPI_ECRIT_PhysiqueChimie_2024.pdf",
    ),
    _e(
        "MPI",
        "Informatique",
        "2024/MPI/2024_MPI5IN.pdf",
        "2024/MPI/MPI_ECRIT_Informatique_2024_v2.pdf",
    ),
    _e("PC", "Maths", "2024/PC/2024_PC1M.pdf", "2024/PC/2024_CCINP_PC_RAPPORT_MATHEMATIQUES.pdf"),
    _e("PC", "Physique", "2024/PC/2024_PC2P.pdf", "2024/PC/2024_CCINP_PC_RAPPORT_PHYSIQUE.pdf"),
    _e(
        "PC",
        "Chimie",
        "2024/PC/2024_PC3C.pdf",
        "2024/PC/2024%20RAPPORT_FINAL_ECRIT_CHIMIE_PC%20(002).pdf",
    ),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "2024/PC/2024_PC7MO.pdf",
        "2024/PC/2024_CCINP_PC_RAPPORT_MODELISATION.pdf",
    ),
    _e(
        "PC",
        "Informatique",
        "2024/PC/2024_PC5IN.pdf",
        "2024/PC/2024_CCINP_PC_RAPPORT_INFORMATIQUE.pdf",
    ),
    _e(
        "PSI",
        "Maths",
        "2024/PSI/2024_PSI1M.pdf",
        "2024/PSI/rapport%20math%C3%A9matiques%202024.pdf",
    ),
    _e(
        "PSI",
        "Physique-chimie",
        "2024/PSI/2024_PSI2PC.pdf",
        "2024/PSI/rapport%20physique-chime%202024.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "2024/PSI/2024_PSI3MO.pdf",
        "2024/PSI/rapport%20modelisation%202024.pdf",
    ),
    _e(
        "PSI",
        "Informatique",
        "2024/PSI/2024_PSI5IN.pdf",
        "2024/PSI/rapport%20informatique%202024.pdf",
    ),
    _e(
        "PSI",
        "Sciences industrielles",
        "2024/PSI/2024_PSI7SI.pdf",
        "2024/PSI/rapport%20sciences%20de%20l'ing%C3%A9nieur%202024.pdf",
    ),
    _e(
        "TSI",
        "Maths",
        "2024/TSI/2024_TSI1M.pdf",
        "2024/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202024%20-%20Math%C3%A9matiques%20-%20VF.pdf",
    ),
    _e(
        "TSI",
        "Physique-chimie",
        "2024/TSI/2024_TSI2PC.pdf",
        "2024/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202024%20-%20Physique-Chimie%20-%20VF.pdf",
    ),
    _e(
        "TSI",
        "Modélisation",
        "2024/TSI/2024_TSI3MO.pdf",
        "2024/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202024%20-%20Mod%C3%A9lisation%20-%20VF.pdf",
    ),
    _e(
        "TSI",
        "Informatique",
        "2024/TSI/2024_TSI5IN.pdf",
        "2024/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202024%20-%20Informatique%20-%20VF.pdf",
    ),
    _e(
        "TSI",
        "Sciences industrielles",
        "2024/TSI/2024_TSI7SI.pdf",
        "2024/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202024%20-%20Sciences%20Industrielles%20-%20VF.pdf",
    ),
    _e("TPC", "Maths", "2024/TPC/2024_TPC1M.pdf", None),  # rapport absent
    _e("TPC", "Physique", "2024/TPC/2024_TPC2P.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "2024/TPC/2024_TPC3C.pdf", None),  # rapport absent
    _e(
        "TPC", "Modélisation de systèmes physiques ou chimiques", "2024/TPC/2024_TPC7MO.pdf", None
    ),  # rapport absent
    _e("TPC", "Informatique", "2024/TPC/2024_TPC5IN.pdf", None),  # rapport absent
]
