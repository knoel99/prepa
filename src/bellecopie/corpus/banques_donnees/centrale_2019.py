"""Concours Centrale-Supélec, session 2019 : 26 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2019 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 146 p., PC 149 p., PSI 162 p., TSI 115 p.) ; une épreuve commune reçoit celui de
sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2019MP_0.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2019PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2019PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2019TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2019, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/M005_0.pdf"),
    _e("MP", "Maths 2", "documents/M010.pdf"),
    _e("MP", "Physique-chimie 1", "documents/P010.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P017.pdf"),
    _e("MP", "Informatique", "documents/N002.pdf"),
    _e("MP", "Sciences industrielles", "documents/S007%2BDR.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/R036.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202019.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/I005.pdf"),
    _e("PC", "Maths 1", "documents/M018.pdf"),
    _e("PC", "Maths 2", "documents/M013.pdf"),
    _e("PC", "Physique 1", "documents/P018.pdf"),
    _e("PC", "Physique 2", "documents/P014.pdf"),
    _e("PC", "Chimie", "documents/X002%2BDR.pdf"),
    _e("PSI", "Maths 1", "documents/M021.pdf"),
    _e("PSI", "Maths 2", "documents/M026.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P006%2BDR.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P007.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S004%2BDR.pdf"),
    _e("TSI", "Maths 1", "documents/M030.pdf"),
    _e("TSI", "Maths 2", "documents/M003.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P015%2BDR.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P011%2BDR.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S006%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R039.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202019.pdf"),
]
