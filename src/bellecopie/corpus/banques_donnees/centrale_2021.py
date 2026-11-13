"""Concours Centrale-Supélec, session 2021 : 26 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2021 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 138 p., PC 155 p., PSI 155 p., TSI 106 p.) ; une épreuve commune reçoit celui de
sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2021MP_0.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2021PC.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2021PSI.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2021TSI.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2021, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/M042.pdf"),
    _e("MP", "Maths 2", "documents/M033.pdf"),
    _e("MP", "Physique-chimie 1", "documents/P039.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P021.pdf"),
    _e("MP", "Informatique", "documents/N006.pdf"),
    _e("MP", "Sciences industrielles", "documents/S013.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/R065.pdf"),
    # Recueil de toutes les langues (30 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202021.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/I007.pdf"),
    _e("PC", "Maths 1", "documents/M036.pdf"),
    _e("PC", "Maths 2", "documents/M037.pdf"),
    _e("PC", "Physique 1", "documents/P036%2BDR.pdf"),
    _e("PC", "Physique 2", "documents/P044%2BDR.pdf"),
    _e("PC", "Chimie", "documents/X006.pdf"),
    _e("PSI", "Maths 1", "documents/M051.pdf"),
    _e("PSI", "Maths 2", "documents/M047.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P037.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P035%2BDR.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S012%2BDR.pdf"),
    _e("TSI", "Maths 1", "documents/M052.pdf"),
    _e("TSI", "Maths 2", "documents/M053.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P047%2BDR.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P038.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S011%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R068.pdf"),
    # Recueil de toutes les langues (30 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202021.pdf"),
]
