"""Concours Commun Mines-Ponts, session 2022 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2022 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : document commun à toutes les épreuves (120 pages, au-delà
des 100 pages de l'API PDF : pour un niveau `jury`, en extraire la section). Sections :
Mathématiques p. 9, Physique p. 33, Chimie p. 53, Informatique p. 64, Sciences industrielles
p. 69, Français p. 79, Langues vivantes p. 91.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2022.zip"
_RAPPORT = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/09/Rapport-Final-Ecrit-2022.pdf"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2022, filiere, matiere, _ZIP, membre, _RAPPORT)


EPREUVES = [
    _e("MP", "Maths 1", "2022/MP/Maths-MP1-2022.pdf"),
    _e("MP", "Maths 2", "2022/MP/Maths-MP2-2022.pdf"),
    _e("MP", "Physique 1", "2022/MP/Physique-MP1-2022.pdf"),
    _e("MP", "Physique 2", "2022/MP/Physique-MP2-2022.pdf"),
    _e("MP", "Chimie", "2022/MP/Chimie-MP-2022.pdf"),
    _e("MP", "Informatique", "2022/MP/Info-Option-MP-2022.pdf"),
    _e("MP", "Sciences industrielles", "2022/MP/SI-MP-2022/SI-MP-2022.pdf"),
    _e("PC", "Maths 1", "2022/PC/Maths-PC1-2022.pdf"),
    _e("PC", "Maths 2", "2022/PC/Maths-PC2-2022.pdf"),
    _e("PC", "Physique 1", "2022/PC/Physique-PC1-2022.pdf"),
    _e("PC", "Physique 2", "2022/PC/Physique-PC2-2022.pdf"),
    _e("PC", "Chimie", "2022/PC/Chimie-PC-2022.pdf"),
    _e("PSI", "Maths 1", "2022/PSI/Maths-PSI1-2022.pdf"),
    _e("PSI", "Maths 2", "2022/PSI/Maths-PSI2-2022.pdf"),
    _e("PSI", "Physique 1", "2022/PSI/Physique-PSI1-2022.pdf"),
    _e("PSI", "Physique 2", "2022/PSI/Physique-PSI2-2022.pdf"),
    _e("PSI", "Chimie", "2022/PSI/Chimie-PSI-2022.pdf"),
    _e("PSI", "Sciences industrielles", "2022/PSI/SI-PSI-2022/Sujet-PSI-2022.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2022/EPREUVES-COMMUNES/IPT-2022.pdf"),
    _e("MP-PC-PSI", "Français", "2022/EPREUVES-COMMUNES/Francais-2022.pdf"),
    _e("MP-PC-PSI", "Langue vivante", "2022/EPREUVES-COMMUNES/Langues-2022.pdf"),
]
