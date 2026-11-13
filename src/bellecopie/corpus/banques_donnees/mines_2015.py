"""Concours Commun Mines-Ponts, session 2015 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2015 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2015.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2015, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2015/MP-2015/Math-MP-1-2015.pdf"),
    _e("MP", "Maths 2", "2015/MP-2015/Math-MP-2-2015.pdf"),
    _e("MP", "Physique 1", "2015/MP-2015/Physique-MP-1-2015.pdf"),
    _e("MP", "Physique 2", "2015/MP-2015/Physique-MP-2-2015.pdf"),
    _e("MP", "Chimie", "2015/MP-2015/Chimie-MP-2015.pdf"),
    _e("MP", "Informatique", "2015/MP-2015/Info-MP-2015.pdf"),
    _e("MP", "Sciences industrielles", "2015/MP-2015/SI-MP-2015.pdf"),
    _e("PC", "Maths 1", "2015/PC-2015/Math-PC-1-2015.pdf"),
    _e("PC", "Maths 2", "2015/PC-2015/Math-PC-2-2015.pdf"),
    _e("PC", "Physique 1", "2015/PC-2015/Physique-PC-1-2015.pdf"),
    _e("PC", "Physique 2", "2015/PC-2015/Physique-PC-2-2015.pdf"),
    _e("PC", "Chimie", "2015/PC-2015/Chimie-PC-2015.pdf"),
    _e("PSI", "Maths 1", "2015/PSI-2015/Math-PSI-1-2015.pdf"),
    _e("PSI", "Maths 2", "2015/PSI-2015/Math-PSI-2-2015.pdf"),
    _e("PSI", "Physique 1", "2015/PSI-2015/Physique-PSI-1-2015.pdf"),
    _e("PSI", "Physique 2", "2015/PSI-2015/Physique-PSI-2-2015.pdf"),
    _e("PSI", "Chimie", "2015/PSI-2015/Chimie-PSI-2015.pdf"),
    _e("PSI", "Sciences industrielles", "2015/PSI-2015/SI-PSI-2015.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2015/EPREUVES-COMMUNES/IPT-2015.pdf"),
    _e("MP-PC-PSI", "Français", "2015/EPREUVES-COMMUNES/Francais-2015.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2015/EPREUVES-COMMUNES/Langues-2015.pdf"),
]
