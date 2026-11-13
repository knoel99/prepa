"""CCINP (ex-CCP), session 2023 : 32 épreuves écrites, 27 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2023, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "MP/2023/MP1M1.pdf", "2023/MP/MP_ECRIT_Maths1_2023_06.09.pdf"),
    _e("MP", "Maths 2", "MP/2023/MP3M2.pdf", "2023/MP/MP_ECRIT_Maths_2_2023_07.09.pdf"),
    _e("MP", "Physique", "MP/2023/MP5P.pdf", "2023/MP/MP_ECRIT_PHYSIQUE_2023_28.09.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "MP/2023/MP2PC.pdf",
        "2023/MP/MP_ECRIT_PhysiqueChimie_2023_07.09.pdf",
    ),
    _e("MP", "Informatique", "MP/2023/MP7IN.pdf", "2023/MP/MP_ECRIT_Informatique%202023_07.09.pdf"),
    _e("MP", "Sciences industrielles", "MP/2023/MP7SI.pdf", "2023/MP/MP_ECRIT_SI_2023_18.09.pdf"),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "Francais-Philo/2023/FP4.pdf",
        "2023/communes/Rapport_FrPh_2023.pdf",
    ),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Anglais",
        "Langues/2023/LVA6AN.pdf",
        "2023/communes/LV_ECRIT_2023_04.12.pdf",
    ),
    _e("MPI", "Maths 1", "MPI/2023/MPI1M1.pdf", "2023/MPI/MPI_ECRIT_Maths_1_2023_11.09.pdf"),
    _e("MPI", "Maths 2", "MPI/2023/MPI3M2.pdf", "2023/MPI/MPI_ECRIT_Maths2_2023_07.09.pdf"),
    _e(
        "MPI",
        "Physique-chimie",
        "MPI/2023/MPI2PC.pdf",
        "2023/MPI/MPI_ECRIT_PhysiqueChimie_2023_07.09.pdf",
    ),
    _e(
        "MPI",
        "Informatique",
        "MPI/2023/MPI5IN.pdf",
        "2023/MPI/MPI_ECRIT_Informatique%202023_18.09.pdf",
    ),
    _e("PC", "Maths", "PC/2023/PC1M.pdf", "2023/PC/PC_RAPPORT_MATHEMATIQUES_2023.pdf"),
    _e("PC", "Physique", "PC/2023/PC2P.pdf", "2023/PC/PC_RAPPORT_PHYSIQUE_2023.pdf"),
    _e(
        "PC",
        "Chimie",
        "PC/2023/PC3C.pdf",
        "2023/PC/2023%20RAPPORT_FINAL_ECRIT_CHIMIE_PC-d%C3%A9finitif.pdf",
    ),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "PC/2023/PC7MO.pdf",
        "2023/PC/PC_RAPPORT_MODELISATION_2023.pdf",
    ),
    _e("PC", "Informatique", "PC/2023/PC5IN.pdf", "2023/PC/PC_RAPPORT_INFORMATIQUE_2023.pdf"),
    _e(
        "PSI",
        "Maths",
        "PSI/2023/PSI1M.pdf",
        "2023/PSI/Rapport%20Math%C3%A9matiques%20PSI%202023.pdf",
    ),
    _e(
        "PSI",
        "Physique-chimie",
        "PSI/2023/PSI2PC.pdf",
        "2023/PSI/Rapport%20Physique_Chimie%20PSI%202023.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "PSI/2023/PSI3MO.pdf",
        "2023/PSI/Rapport%20Modelisation%20PSI%202023.pdf",
    ),
    _e(
        "PSI",
        "Informatique",
        "PSI/2023/PSI5IN.pdf",
        "2023/PSI/Rapport%20Informatique%20PSI%202023.pdf",
    ),
    _e(
        "PSI",
        "Sciences industrielles",
        "PSI/2023/PSI7SI.pdf",
        "2023/PSI/Rapport%20SII%20PSI%202023.pdf",
    ),
    _e("TSI", "Maths", "TSI/2023/TSI1M.pdf", "2023/TSI/Rapport2023_Math%C3%A9matiques_V3.pdf"),
    _e(
        "TSI",
        "Physique-chimie",
        "TSI/2023/TSI2PC.pdf",
        "2023/TSI/%C3%A9crits_Physique-Chimie%20-%20V3.pdf",
    ),
    _e(
        "TSI",
        "Modélisation",
        "TSI/2023/TSI3MO.pdf",
        "2023/TSI/%C3%A9crits_Mod%C3%A9lisation%20-%20V3.pdf",
    ),
    _e("TSI", "Informatique", "TSI/2023/TSI5IN.pdf", "2023/TSI/Rapport2023_Informatique_V4.pdf"),
    _e(
        "TSI",
        "Sciences industrielles",
        "TSI/2023/TSI7SI.pdf",
        "2023/TSI/Rapport_Sciences%20Industrielles%20-%20V3.pdf",
    ),
    _e("TPC", "Maths", "TPC/2023/TPC1M.pdf", None),  # rapport absent
    _e("TPC", "Physique", "TPC/2023/TPC2P.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "TPC/2023/TPC3C.pdf", None),  # rapport absent
    _e(
        "TPC", "Modélisation de systèmes physiques ou chimiques", "TPC/2023/TPC7MO.pdf", None
    ),  # rapport absent
    _e("TPC", "Informatique", "TPC/2023/TPC5IN.pdf", None),  # rapport absent
]
