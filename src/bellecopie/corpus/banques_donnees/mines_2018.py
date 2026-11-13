"""Concours Commun Mines-Ponts, session 2018 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2018 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2018.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2018, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2018/MP-2018/Maths-MP-1-2018.pdf"),
    _e("MP", "Maths 2", "2018/MP-2018/Maths-MP-2-2018.pdf"),
    _e("MP", "Physique 1", "2018/MP-2018/Physique-MP-1-2018.pdf"),
    _e("MP", "Physique 2", "2018/MP-2018/Physique-MP-2-2018.pdf"),
    _e("MP", "Chimie", "2018/MP-2018/Chimie-MP-2018.pdf"),
    _e("MP", "Informatique", "2018/MP-2018/Info-MP-2018.pdf"),
    _e("MP", "Sciences industrielles", "2018/MP-2018/SI-MP-2018.pdf"),
    _e("PC", "Maths 1", "2018/PC-2018/Maths-PC-1-2018.pdf"),
    _e("PC", "Maths 2", "2018/PC-2018/Maths-PC-2-2018.pdf"),
    _e("PC", "Physique 1", "2018/PC-2018/Physique-PC-1-2018.pdf"),
    _e("PC", "Physique 2", "2018/PC-2018/Physique-PC-2-2018.pdf"),
    _e("PC", "Chimie", "2018/PC-2018/Chimie-PC-2018.pdf"),
    _e("PSI", "Maths 1", "2018/PSI-2018/Maths-PSI-1-2018.pdf"),
    _e("PSI", "Maths 2", "2018/PSI-2018/Maths-PSI-2-2018.pdf"),
    _e("PSI", "Physique 1", "2018/PSI-2018/Physique-PSI-1-2018.pdf"),
    _e("PSI", "Physique 2", "2018/PSI-2018/Physique-PSI-2-2018.pdf"),
    _e("PSI", "Chimie", "2018/PSI-2018/Chimie-PSI-2018.pdf"),
    _e("PSI", "Sciences industrielles", "2018/PSI-2018/SI-PSI-2018.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2018/EPREUVES-COMMUNES-2018/Info-pour-tous-2018.pdf"),
    _e("MP-PC-PSI", "Français", "2018/EPREUVES-COMMUNES-2018/Francais-2018.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2018/EPREUVES-COMMUNES-2018/Langues-2018.pdf"),
]
