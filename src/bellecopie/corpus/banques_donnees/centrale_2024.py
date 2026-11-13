"""Concours Centrale-Supélec, session 2024 : 28 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2024 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 126 p., MPI 113 p., PC 134 p., PSI 152 p., TSI 114 p.) ; une épreuve commune
reçoit celui de sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20CCS%202024%20MP.pdf",
    "MPI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2024MPI.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20CCS%202024%20PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20CCS%202024%20PSI_0.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2024TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2024, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Physique-chimie 1", "2025-01/P030.pdf"),
    _e("MP", "Physique-chimie 2", "2025-01/P070.pdf"),
    _e("MP", "Informatique", "2025-01/N004.pdf"),
    _e("MP", "Sciences industrielles", "2025-01/S026.pdf"),
    _e("MP-MPI", "Maths 1", "2025-01/M055.pdf"),
    _e("MP-MPI", "Maths 2", "2025-01/M064.pdf"),
    _e("MP-MPI-PC-PSI", "Rédaction", "2025-01/R118.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("MP-MPI-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-MPI-PC-PSI%202024_3.pdf"),
    _e("MPI", "Physique-chimie 1", "2025-01/P064.pdf"),
    _e("MPI", "Physique-chimie 2", "2025-01/P063.pdf"),
    _e("MPI", "Informatique", "2025-01/I016.pdf"),
    _e("PC", "Maths 1", "2025-01/M069.pdf"),
    _e("PC", "Maths 2", "2025-01/M063.pdf"),
    _e("PC", "Physique 1", "2025-01/P069.pdf"),
    _e("PC", "Physique 2", "2025-01/P045.pdf"),
    _e("PC", "Chimie", "2025-01/X008.pdf"),
    _e("PSI", "Maths 1", "2025-01/M070.pdf"),
    _e("PSI", "Maths 2", "2025-01/M071.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P053_6.pdf"),
    _e("PSI", "Physique-chimie 2", "2025-01/P067.pdf"),
    _e("PSI", "Sciences industrielles", "2025-01/S018.pdf"),
    _e("TSI", "Maths 1", "2025-01/M072.pdf"),
    _e("TSI", "Maths 2", "2025-01/M028.pdf"),
    _e("TSI", "Physique-chimie 1", "2025-01/P073.pdf"),
    _e("TSI", "Physique-chimie 2", "2025-01/P050.pdf"),
    _e("TSI", "Sciences industrielles", "2025-01/S022.pdf"),
    _e("TSI", "Rédaction", "2025-01/R123.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202024_0.pdf"),
]
