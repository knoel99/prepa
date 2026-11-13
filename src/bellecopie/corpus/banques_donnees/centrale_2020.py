"""Concours Centrale-Supélec, session 2020 : 26 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2020 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 66 p., PC 72 p., PSI 60 p., TSI 55 p.) ; une épreuve commune reçoit celui de sa
première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2020MP_0.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2020PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2020PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2020TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2020, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/M032.pdf"),
    _e("MP", "Maths 2", "documents/M022.pdf"),
    _e("MP", "Physique-chimie 1", "documents/P019.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P031.pdf"),
    _e("MP", "Informatique", "documents/N005.pdf"),
    _e("MP", "Sciences industrielles", "documents/S009%2BDR.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/R044.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202020.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/I001.pdf"),
    _e("PC", "Maths 1", "documents/M034.pdf"),
    _e("PC", "Maths 2", "documents/M025.pdf"),
    _e("PC", "Physique 1", "documents/P013.pdf"),
    _e("PC", "Physique 2", "documents/P005.pdf"),
    _e("PC", "Chimie", "documents/X004%2BDR.pdf"),
    _e("PSI", "Maths 1", "documents/M002.pdf"),
    _e("PSI", "Maths 2", "documents/M027.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P028.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P016.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S010%2BDR.pdf"),
    _e("TSI", "Maths 1", "documents/M020.pdf"),
    _e("TSI", "Maths 2", "documents/M019.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P025.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P024%2BDR.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S008%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R044t.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202020.pdf"),
]
