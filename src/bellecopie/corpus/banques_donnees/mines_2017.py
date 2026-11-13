"""Concours Commun Mines-Ponts, session 2017 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2017 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2017.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2017, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2017/MP-2017/Math-MP-1-2017.pdf"),
    _e("MP", "Maths 2", "2017/MP-2017/Maths-MP-2-2017.pdf"),
    _e("MP", "Physique 1", "2017/MP-2017/Physique-MP-1-2017.pdf"),
    _e("MP", "Physique 2", "2017/MP-2017/Physique-MP-2-2017.pdf"),
    _e("MP", "Chimie", "2017/MP-2017/Chimie-MP-2017.pdf"),
    _e("MP", "Informatique", "2017/MP-2017/Info MP-2017.pdf"),
    _e("MP", "Sciences industrielles", "2017/MP-2017/SI-MP-2017.pdf"),
    _e("PC", "Maths 1", "2017/PC-2017/Maths-PC-1-2017.pdf"),
    _e("PC", "Maths 2", "2017/PC-2017/Maths-PC-2-2017.pdf"),
    _e("PC", "Physique 1", "2017/PC-2017/Physique-PC-1-2017.pdf"),
    _e("PC", "Physique 2", "2017/PC-2017/Physique-PC-2-2017.pdf"),
    _e("PC", "Chimie", "2017/PC-2017/Chimie-PC-2017.pdf"),
    _e("PSI", "Maths 1", "2017/PSI-2017/Maths-PSI-1-2017.pdf"),
    _e("PSI", "Maths 2", "2017/PSI-2017/Maths-PSI-2-2017.pdf"),
    _e("PSI", "Physique 1", "2017/PSI-2017/Physique-PSI-1-2017.pdf"),
    _e("PSI", "Physique 2", "2017/PSI-2017/Physique-PSI-2-2017.pdf"),
    _e("PSI", "Chimie", "2017/PSI-2017/Chimie-PSI-2017.pdf"),
    _e("PSI", "Sciences industrielles", "2017/PSI-2017/SI-PSI-2017.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2017/EPREUVES-COMMUNES/IPT-2017.pdf"),
    _e("MP-PC-PSI", "Français", "2017/EPREUVES-COMMUNES/Francais-2017.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2017/EPREUVES-COMMUNES/Langues-2017.pdf"),
]
