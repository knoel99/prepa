"""Concours Commun Mines-Ponts, session 2016 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2016 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2016.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2016, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2016/MP-2016/Math-MP-1-2016.pdf"),
    _e("MP", "Maths 2", "2016/MP-2016/Math-MP-2-2016.pdf"),
    _e("MP", "Physique 1", "2016/MP-2016/Physique-MP-1-2016.pdf"),
    _e("MP", "Physique 2", "2016/MP-2016/Physique-MP-2-2016.pdf"),
    _e("MP", "Chimie", "2016/MP-2016/Chimie-MP-2016.pdf"),
    _e("MP", "Informatique", "2016/MP-2016/Info-MP-2016.pdf"),
    _e("MP", "Sciences industrielles", "2016/MP-2016/SI-MP-2016.pdf"),
    _e("PC", "Maths 1", "2016/PC-2016/Maths-PC-1-2016.pdf"),
    _e("PC", "Maths 2", "2016/PC-2016/Maths-PC-2-2016.pdf"),
    _e("PC", "Physique 1", "2016/PC-2016/Physique-PC-1-2016.pdf"),
    _e("PC", "Physique 2", "2016/PC-2016/Physique-PC-2-2016.pdf"),
    _e("PC", "Chimie", "2016/PC-2016/Chimie-PC-2016.pdf"),
    _e("PSI", "Maths 1", "2016/PSI-2016/Maths-PSI-1-2016.pdf"),
    _e("PSI", "Maths 2", "2016/PSI-2016/Maths-PSI-2-2016.pdf"),
    _e("PSI", "Physique 1", "2016/PSI-2016/Physique-PSI-1-2016.pdf"),
    _e("PSI", "Physique 2", "2016/PSI-2016/Physique-PSI-2-2016.pdf"),
    _e("PSI", "Chimie", "2016/PSI-2016/Chimie-PSI-2016.pdf"),
    _e("PSI", "Sciences industrielles", "2016/PSI-2016/SI-PSI-2016.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2016/EPREUVES-COMMUNES/IPT-2016.pdf"),
    _e("MP-PC-PSI", "Français", "2016/EPREUVES-COMMUNES/Francais-2016.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2016/EPREUVES-COMMUNES/Langues-2016.pdf"),
]
