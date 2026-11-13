"""Concours Commun Mines-Ponts, session 2020 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2020 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2020.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2020, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2020/MP/Math-MP-1-2020.pdf"),
    _e("MP", "Maths 2", "2020/MP/Math-MP-2-2020.pdf"),
    _e("MP", "Physique 1", "2020/MP/Physique-MP-1-2020.pdf"),
    _e("MP", "Physique 2", "2020/MP/Physique-MP-2-2020.pdf"),
    _e("MP", "Chimie", "2020/MP/Chimie-MP-2020.pdf"),
    _e("MP", "Informatique", "2020/MP/Info-option-MP-2020.pdf"),
    _e("MP", "Sciences industrielles", "2020/MP/SI-MP-Sujet-2020.pdf"),
    _e("PC", "Maths 1", "2020/PC/Math-PC-1-2020.pdf"),
    _e("PC", "Maths 2", "2020/PC/Math-PC-2-2020.pdf"),
    _e("PC", "Physique 1", "2020/PC/Physique-PC-1-2020.pdf"),
    _e("PC", "Physique 2", "2020/PC/Physique-PC-2-2020.pdf"),
    _e("PC", "Chimie", "2020/PC/Chimie-PC-2020.pdf"),
    _e("PSI", "Maths 1", "2020/PSI/Math-PSI-1-2020.pdf"),
    _e("PSI", "Maths 2", "2020/PSI/Math-PSI-2-2020.pdf"),
    _e("PSI", "Physique 1", "2020/PSI/Physique-PSI-1-2020.pdf"),
    _e("PSI", "Physique 2", "2020/PSI/Physique-PSI-2-2020.pdf"),
    _e("PSI", "Chimie", "2020/PSI/Chimie-PSI-2020.pdf"),
    _e("PSI", "Sciences industrielles", "2020/PSI/SI-PSI-Sujet-2020.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2020/EPREUVES-COMMUNES/IPT-2020.pdf"),
    _e("MP-PC-PSI", "Français", "2020/EPREUVES-COMMUNES/Francais-2020.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2020/EPREUVES-COMMUNES/Langues-2020.pdf"),
]
