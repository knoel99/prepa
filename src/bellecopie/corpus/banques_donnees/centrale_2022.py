"""Concours Centrale-Supélec, session 2022 : 26 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2022 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 137 p., PC 145 p., PSI 158 p., TSI 114 p.) ; une épreuve commune reçoit celui de
sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2022MP_0.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2022PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2022PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2022TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2022, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/M035.pdf"),
    _e("MP", "Maths 2", "documents/M041.pdf"),
    _e("MP", "Physique-chimie 1", "documents/P040.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P049%2BDR.pdf"),
    _e("MP", "Informatique", "documents/N007.pdf"),
    _e("MP", "Sciences industrielles", "documents/S015%2BDR.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/R074.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202022.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/I004.pdf"),
    _e("PC", "Maths 1", "documents/M043.pdf"),
    _e("PC", "Maths 2", "documents/M050.pdf"),
    _e("PC", "Physique 1", "documents/P004%2BDR.pdf"),
    _e("PC", "Physique 2", "documents/P043%2BDR.pdf"),
    _e("PC", "Chimie", "documents/X005%2BDR.pdf"),
    _e("PSI", "Maths 1", "documents/M060.pdf"),
    _e("PSI", "Maths 2", "documents/M046.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P026.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P041.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S016.pdf"),
    _e("TSI", "Maths 1", "documents/M039.pdf"),
    _e("TSI", "Maths 2", "documents/M054.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P048%2BDR.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P051.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S014%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R081.pdf"),
    # Recueil de toutes les langues (31 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202022.pdf"),
]
