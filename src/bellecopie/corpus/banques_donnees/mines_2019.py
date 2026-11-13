"""Concours Commun Mines-Ponts, session 2019 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2019 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : absent — la page « Rapports et Bilans » (concoursminesponts.fr/archives/)
ne publie les rapports écrits qu'à partir de la session 2021.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2019.zip"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2019, filiere, matiere, _ZIP, membre, None)


EPREUVES = [
    _e("MP", "Maths 1", "2019/MP-2019/Maths-MP-1-2019.pdf"),
    _e("MP", "Maths 2", "2019/MP-2019/Math-MP-2-2019.pdf"),
    _e("MP", "Physique 1", "2019/MP-2019/Physique-MP-1-2019.pdf"),
    _e("MP", "Physique 2", "2019/MP-2019/Physique-MP-2-2019.pdf"),
    _e("MP", "Chimie", "2019/MP-2019/CHIMIE-MP-2019.pdf"),
    _e("MP", "Informatique", "2019/MP-2019/Info-Opt-2019.pdf"),
    _e("MP", "Sciences industrielles", "2019/MP-2019/MP---SI.zip#MP - SI/SUJET-SI-MP-2019.pdf"),
    _e("PC", "Maths 1", "2019/PC-2019/Maths-PC-1-2019.pdf"),
    _e("PC", "Maths 2", "2019/PC-2019/Maths-PC-2-2019.pdf"),
    _e("PC", "Physique 1", "2019/PC-2019/Physique-PC-1-2019.pdf"),
    _e("PC", "Physique 2", "2019/PC-2019/Physique-PC-2-2019.pdf"),
    _e("PC", "Chimie", "2019/PC-2019/CHIMIE-PC-2019.pdf"),
    _e("PSI", "Maths 1", "2019/PSI-2019/Maths-PSI-1-2019.pdf"),
    _e("PSI", "Maths 2", "2019/PSI-2019/Maths-PSI-2-2019.pdf"),
    _e("PSI", "Physique 1", "2019/PSI-2019/Physique-PSI-1-2019.pdf"),
    _e("PSI", "Physique 2", "2019/PSI-2019/Physique-PSI-2-2019.pdf"),
    _e("PSI", "Chimie", "2019/PSI-2019/CHIMIE-PSI-2019.pdf"),
    _e(
        "PSI", "Sciences industrielles", "2019/PSI-2019/PSI---SI.zip#PSI - SI/SUJET-SI-PSI-2019.pdf"
    ),
    _e("MP-PC-PSI", "Informatique commune", "2019/EPREUVES-COMMUNES-2019/IPT-2019.pdf"),
    _e("MP-PC-PSI", "Français", "2019/EPREUVES-COMMUNES-2019/Francais-2019.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2019/EPREUVES-COMMUNES-2019/Langues-2019.pdf"),
]
