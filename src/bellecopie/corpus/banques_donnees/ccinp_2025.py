"""CCINP (ex-CCP), session 2025 : 32 épreuves écrites, 27 rapports de jury.

Relevé sur concours-commun-inp.fr, pages « Annales » de chaque filière et des épreuves
communes : un sujet et, s'il est publié, un rapport par épreuve (pages de garde contrôlées).
« Rapport absent » : aucun lien de rapport sur la page de la banque pour cette épreuve.
"""

from ._ccinp import ccinp


def _e(filiere: str, matiere: str, sujet: str, rapport: str | None):
    return ccinp(2025, filiere, matiere, sujet, rapport)


EPREUVES = [
    _e("MP", "Maths 1", "2025/MP/Maths1_2025.pdf", "2025/MP/MP_ECRIT_Maths_1_2025_17.09.pdf"),
    _e("MP", "Maths 2", "2025/MP/Maths%202_2025.pdf", "2025/MP/MP_ECRIT_Maths_2_2025_17.09.pdf"),
    _e("MP", "Physique", "2025/MP/Physique_2025.pdf", "2025/MP/MP_ECRIT_Physique_2025_17.09.pdf"),
    _e(
        "MP",
        "Physique-chimie",
        "2025/MP/Physique_Chimie_2025.pdf",
        "2025/MP/MP_ECRIT_PhysChimie_2025_17.09.pdf",
    ),
    _e(
        "MP",
        "Informatique",
        "2025/MP/Informatique_2025.pdf",
        "2025/MP/MP_ECRIT_Informatique%202025_10.pdf",
    ),
    _e(
        "MP",
        "Sciences industrielles",
        "2025/MP/Sciences%20Industrielles_2025.pdf",
        "2025/MP/MP_ECRIT_SI_2025_17.09.pdf",
    ),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Français-philosophie",
        "2025/Ep%20Communes/Fran%C3%A7ais-Philosophie_2025.pdf",
        "2025/Ep%20Communes/Rapport%20Fran%C3%A7ais-Philosophie%202025_VF.pdf",
    ),
    _e(
        "MP-MPI-PC-PSI-TPC-TSI",
        "Anglais",
        "2025/Ep%20Communes/LVA_Anglais_2025.pdf",
        "2025/Ep%20Communes/LV_RAPPORT_ECRIT_2025_16.10.pdf",
    ),
    _e("MPI", "Maths 1", "2025/MPI/Maths1_2025.pdf", "2025/MPI/MPI_ECRIT_Maths_1_2025_17.09.pdf"),
    _e("MPI", "Maths 2", "2025/MPI/Maths2_2025.pdf", "2025/MPI/MPI_ECRIT_Maths_2_2025_17.09.pdf"),
    _e(
        "MPI",
        "Physique-chimie",
        "2025/MPI/Physique_Chimie_2025.pdf",
        "2025/MPI/MPI_ECRIT_PhysiqueChimie_2025_17.09.pdf",
    ),
    _e(
        "MPI",
        "Informatique",
        "2025/MPI/Informatique_2025.pdf",
        "2025/MPI/MPI_ECRIT_Informatique_2025_17.09.pdf",
    ),
    _e("PC", "Maths", "2025/PC/Maths-2025.pdf", "2025/PC/CCINP_PC_RAPPORT_MATHEMATIQUES_2025.pdf"),
    _e("PC", "Physique", "2025/PC/Physique_2025.pdf", "2025/PC/CCINP_PC_RAPPORT_PHYSIQUE_2025.pdf"),
    _e("PC", "Chimie", "2025/PC/Chimie_2025.pdf", "2025/PC/2025_Rapport_ECRIT_CHIMIE_PC.pdf"),
    _e(
        "PC",
        "Modélisation de systèmes physiques ou chimiques",
        "2025/PC/Modelisation_2025.pdf",
        "2025/PC/CCINP_PC_RAPPORT_MODELISATION_2025.pdf",
    ),
    _e(
        "PC",
        "Informatique",
        "2025/PC/Informatique_2025.pdf",
        "2025/PC/CCINP_PC_RAPPORT_INFORMATIQUE_2025.pdf",
    ),
    _e(
        "PSI",
        "Maths",
        "2025/PSI/Maths_2025.pdf",
        "2025/PSI/Rapport%20Ecrits%20Mathematiques%20PSI%202025.pdf",
    ),
    _e(
        "PSI",
        "Physique-chimie",
        "2025/PSI/Physique_Chimie_2025.pdf",
        "2025/PSI/Rapport%20Ecrits%20Physique-Chimie%20PSI%202025.pdf",
    ),
    _e(
        "PSI",
        "Modélisation et ingénierie numérique",
        "2025/PSI/Modelisation_2025.pdf",
        "2025/PSI/Rapport%20Ecrits%20Modelisation%20PSI%202025.pdf",
    ),
    _e(
        "PSI",
        "Informatique",
        "2025/PSI/Informatique_2025.pdf",
        "2025/PSI/Rapport%20Ecrits%20Informatique%20PSI%202025.pdf",
    ),
    _e(
        "PSI",
        "Sciences industrielles",
        "2025/PSI/Sciences%20Industrielles_2025.pdf",
        "2025/PSI/Rapport%20Ecrits%20Sciences%20Industrielles%20PSI%202025.pdf",
    ),
    _e(
        "TSI",
        "Maths",
        "2025/TSI/Maths_2025.pdf",
        "2025/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202025%20-%20Math%C3%A9matiques%20VF.pdf",
    ),
    _e(
        "TSI",
        "Physique-chimie",
        "2025/TSI/Physique_Chimie_2025.pdf",
        "2025/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202025%20-%20Physique-Chimie%20VF.pdf",
    ),
    _e(
        "TSI",
        "Modélisation",
        "2025/TSI/Mod%C3%A9lisation_2025.pdf",
        "2025/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202025%20-%20Mod%C3%A9lisation%20VF.pdf",
    ),
    _e(
        "TSI",
        "Informatique",
        "2025/TSI/Informatique_2025.pdf",
        "2025/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202025%20-%20Informatique%20VF.pdf",
    ),
    _e(
        "TSI",
        "Sciences industrielles",
        "2025/TSI/Sciences%20Industrielles_2025.pdf",
        "2025/TSI/Rapport%20Epreuves%20%C3%A9crites%20TSI%202025%20-%20Sciences%20Industrielles%20VF.pdf",
    ),
    _e("TPC", "Maths", "2025/TPC/Maths_2025.pdf", None),  # rapport absent
    _e("TPC", "Physique", "2025/TPC/Physique_2025.pdf", None),  # rapport absent
    _e("TPC", "Chimie", "2025/TPC/Chimie_2025.pdf", None),  # rapport absent
    _e(
        "TPC",
        "Modélisation de systèmes physiques ou chimiques",
        "2025/TPC/Modelisation_2025.pdf",
        None,
    ),  # rapport absent
    _e("TPC", "Informatique", "2025/TPC/Informatique_2025.pdf", None),  # rapport absent
]
