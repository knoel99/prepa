"""Concours Centrale-Supélec, session 2017 : 9 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2017 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 140 p.) ; une épreuve commune reçoit celui de sa première filière.
Rapports PC, PSI et TSI 2017 : absents du site (aucun sujet 2017 non plus pour ces onglets).
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/rapCS2017MP_0.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2017, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Maths 1", "documents/2015-106.pdf"),
    _e("MP", "Maths 2", "documents/2015-006.pdf"),
    _e("MP", "Physique-chimie 1", "documents/2016-011.pdf"),
    _e("MP", "Physique-chimie 2", "documents/2016-002%2BDR.pdf"),
    _e("MP", "Informatique", "documents/2016-013.pdf"),
    _e("MP", "Sciences industrielles", "documents/2016-001%2BDR.pdf"),
    _e("MP-PC-PSI", "Rédaction", "documents/2016-210.pdf"),
    # Recueil de toutes les langues (30 p.), l'anglais en tête.
    _e("MP-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-PC-PSI%202017.pdf"),
    _e("MP-PC-PSI-TSI", "Informatique commune", "documents/2014-028.pdf"),
]
