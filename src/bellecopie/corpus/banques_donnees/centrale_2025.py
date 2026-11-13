"""Concours Centrale-Supélec, session 2025 : 28 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2025 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 132 p., MPI 123 p., PC 136 p., PSI 160 p., TSI 126 p.) ; une épreuve commune
reçoit celui de sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapports_Jury_2025_MP.pdf",
    "MPI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapports_Jury_2025_MPI.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapports_Jury_2025_PC_1.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapports_Jury_2025_PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapports_Jury_2025_TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2025, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Physique-chimie 1", "documents/P084.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P078_0.pdf"),
    _e("MP", "Informatique", "documents/I019.pdf"),
    _e("MP", "Sciences industrielles", "documents/S023_0.pdf"),
    _e("MP-MPI", "Maths 1", "documents/M062.pdf"),
    _e("MP-MPI", "Maths 2", "documents/M065.pdf"),
    _e("MP-MPI-PC-PSI", "Rédaction", "documents/R129.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("MP-MPI-PC-PSI", "Anglais", "documents/G055-LV08.pdf"),
    _e("MPI", "Physique-chimie 1", "documents/P076.pdf"),
    _e("MPI", "Physique-chimie 2", "documents/P088.pdf"),
    _e("MPI", "Informatique", "documents/I020.pdf"),
    _e("PC", "Maths 1", "documents/M076.pdf"),
    _e("PC", "Maths 2", "documents/M074.pdf"),
    _e("PC", "Physique 1", "documents/P055_0.pdf"),
    _e("PC", "Physique 2", "documents/P077.pdf"),
    _e("PC", "Chimie", "documents/X010.pdf"),
    _e("PSI", "Maths 1", "documents/M073_0.pdf"),
    _e("PSI", "Maths 2", "documents/M038.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P079_1.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P085_0.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S025_0.pdf"),
    _e("TSI", "Maths 1", "documents/M092_1.pdf"),
    _e("TSI", "Maths 2", "documents/M083.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P090.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P082.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S024.pdf"),
    _e("TSI", "Rédaction", "documents/R130%20TSI.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/G056-LV08.pdf"),
]
