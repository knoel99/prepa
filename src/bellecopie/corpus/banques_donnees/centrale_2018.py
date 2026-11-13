"""Concours Centrale-Supélec, session 2018 : 26 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2018 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 136 p., PC 140 p., PSI 142 p., TSI 112 p.) ; une épreuve commune reçoit celui de
sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2018MP_0.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2018PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2018PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2018TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2018, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/M007.pdf"),
    _e("MP", "Maths 2", "documents/M006.pdf"),
    _e("MP", "Physique-chimie 1", "documents/P009.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P027.pdf"),
    _e("MP", "Informatique", "documents/N001.pdf"),
    _e("MP", "Sciences industrielles", "documents/S001%2BDR.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/R005.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202018.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/I003.pdf"),
    _e("PC", "Maths 1", "documents/M011.pdf"),
    _e("PC", "Maths 2", "documents/M012.pdf"),
    _e("PC", "Physique 1", "documents/P029.pdf"),
    _e("PC", "Physique 2", "documents/P003.pdf"),
    _e("PC", "Chimie", "documents/X001.pdf"),
    _e("PSI", "Maths 1", "documents/M015.pdf"),
    _e("PSI", "Maths 2", "documents/M001.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P001.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P002.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S002%2BDR.pdf"),
    _e("TSI", "Maths 1", "documents/M016.pdf"),
    _e("TSI", "Maths 2", "documents/M017.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P022%2BDR.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P023.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S003%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R018.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202018.pdf"),
]
