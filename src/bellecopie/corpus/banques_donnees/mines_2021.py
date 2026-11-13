"""Concours Commun Mines-Ponts, session 2021 : 21 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2021 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : document commun à toutes les épreuves (110 pages, au-delà
des 100 pages de l'API PDF : pour un niveau `jury`, en extraire la section). Sections :
Mathématiques p. 9, Physique p. 32, Chimie p. 50, Informatique p. 58, Sciences industrielles
p. 64, Français p. 72, Langues vivantes p. 85.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2021.zip"
_RAPPORT = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/09/Rapport-Final-Ecrit-2021.pdf"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2021, filiere, matiere, _ZIP, membre, _RAPPORT)


EPREUVES = [
    _e("MP", "Maths 1", "2021/MP/Maths-MP-1-2021.pdf"),
    _e("MP", "Maths 2", "2021/MP/Maths-MP-2-2021.pdf"),
    _e("MP", "Physique 1", "2021/MP/Physique-MP-1-2021.pdf"),
    _e("MP", "Physique 2", "2021/MP/Physique-MP-2-2021.pdf"),
    _e("MP", "Chimie", "2021/MP/Chimie-MP-2021.pdf"),
    _e("MP", "Informatique", "2021/MP/InfoMP-2021.pdf"),
    _e("MP", "Sciences industrielles", "2021/MP/SI-MP-2021/SI-MP-2021-Enonce.pdf"),
    _e("PC", "Maths 1", "2021/PC/Maths-PC-1-2021.pdf"),
    _e("PC", "Maths 2", "2021/PC/Maths-PC-2-2021.pdf"),
    _e("PC", "Physique 1", "2021/PC/Physique-PC-1-2021.pdf"),
    _e("PC", "Physique 2", "2021/PC/Physique-PC-2-2021.pdf"),
    _e("PC", "Chimie", "2021/PC/Chimie-PC-2021.pdf"),
    _e("PSI", "Maths 1", "2021/PSI/Maths-PSI-1-2021.pdf"),
    _e("PSI", "Maths 2", "2021/PSI/Maths-PSI-2-2021.pdf"),
    _e("PSI", "Physique 1", "2021/PSI/Physique-PSI-1-2021.pdf"),
    _e("PSI", "Physique 2", "2021/PSI/Physique-PSI-2-2021.pdf"),
    _e("PSI", "Chimie", "2021/PSI/Chimie-PSI-2021.pdf"),
    _e("PSI", "Sciences industrielles", "2021/PSI/SI-PSI-2021/SI-PSI-2021-Enonce.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2021/EPREUVES-COMMUNES/IPT-2021.pdf"),
    _e("MP-PC-PSI", "Français", "2021/EPREUVES-COMMUNES/Franc\u2560\u00baais-2021.pdf"),
    # ↑ nom stocké sans drapeau UTF-8 dans l'archive : « Français » décodé en CP437 par zipfile.
    _e("MP-PC-PSI", "Langue vivante", "2021/EPREUVES-COMMUNES/Langues-2021.pdf"),
]
