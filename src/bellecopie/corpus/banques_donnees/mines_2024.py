"""Concours Commun Mines-Ponts, session 2024 : 27 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2024 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : document commun à toutes les épreuves (140 pages, au-delà
des 100 pages de l'API PDF : pour un niveau `jury`, en extraire la section). Sections :
Mathématiques p. 7, Physique p. 18, Chimie p. 29, Informatique p. 34, Sciences industrielles
p. 40, Français p. 46, Langues vivantes p. 49 ; annexes par épreuve p. 75–140.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2024.zip"
_RAPPORT = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/09/Rapport-Final-Ecrit-2024.pdf"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2024, filiere, matiere, _ZIP, membre, _RAPPORT)


EPREUVES = [
    _e("MP", "Maths 1", "2024/Maths/Maths-MP-1.pdf"),
    _e("MP", "Maths 2", "2024/Maths/Maths-MP-2.pdf"),
    _e("MP", "Physique 1", "2024/Physique/Physique-MP-1-2024.pdf"),
    _e("MP", "Physique 2", "2024/Physique/Physique-MP-2-2024.pdf"),
    _e("MP", "Chimie", "2024/Chimie/Chimie-MP.pdf"),
    _e("MP", "Informatique", "2024/Informatique/Info-MP.pdf"),
    _e("MP", "Sciences industrielles", "2024/SI/MP/SI-MP.pdf"),
    _e("MPI", "Maths 1", "2024/Maths/Maths-MPI-1.pdf"),
    _e("MPI", "Maths 2", "2024/Maths/Maths-MPI-2.pdf"),
    _e("MPI", "Physique 1", "2024/Physique/Physique-MPI-1-2024.pdf"),
    _e("MPI", "Physique 2", "2024/Physique/Physique-MPI-2-2024.pdf"),
    _e("MPI", "Informatique 1", "2024/Informatique/INFO-1-MPI.pdf"),
    _e("MPI", "Informatique 2", "2024/Informatique/INFO-2-MPI.pdf"),
    _e("PC", "Maths 1", "2024/Maths/Maths-PC-1.pdf"),
    _e("PC", "Maths 2", "2024/Maths/Maths-PC-2.pdf"),
    _e("PC", "Physique 1", "2024/Physique/Physique-PC-1-2024.pdf"),
    _e("PC", "Physique 2", "2024/Physique/Physique-PC-2-2024.pdf"),
    _e("PC", "Chimie", "2024/Chimie/Chimie-PC.pdf"),
    _e("PSI", "Maths 1", "2024/Maths/Maths-PSI-1.pdf"),
    _e("PSI", "Maths 2", "2024/Maths/Maths-PSI-2.pdf"),
    _e("PSI", "Physique 1", "2024/Physique/Physique-PSI-1-2024.pdf"),
    _e("PSI", "Physique 2", "2024/Physique/Physique-PSI-2-2024.pdf"),
    _e("PSI", "Chimie", "2024/Chimie/Chimie-PSI.pdf"),
    _e("PSI", "Sciences industrielles", "2024/SI/PSI/SI-PSI.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "2024/Informatique/Informatique commune-MP-PC-PSI.pdf"),
    _e("MP-MPI-PC-PSI", "Français", "2024/Francais.pdf"),
    _e("MP-MPI-PC-PSI", "Langue vivante", "2024/Langues.pdf"),
]
