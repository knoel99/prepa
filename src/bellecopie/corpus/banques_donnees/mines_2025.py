"""Concours Commun Mines-Ponts, session 2025 : 27 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2025 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : document commun à toutes les épreuves (119 pages, au-delà
des 100 pages de l'API PDF : pour un niveau `jury`, en extraire la section). Sections :
Mathématiques p. 7, Physique p. 16, Chimie p. 26, Informatique p. 31, Sciences industrielles
p. 38, Français p. 41, Langues vivantes p. 44 ; annexes par épreuve p. 65–119.
"""

from ._mines import mines

_ZIP = "https://concoursminesponts.fr/wp-content/uploads/2025/04/SUJETS-2025.zip"
_RAPPORT = "https://concoursminesponts.fr/wp-content/uploads/2025/10/Rapport-Ecrit-2025-VF.pdf"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2025, filiere, matiere, _ZIP, membre, _RAPPORT)


EPREUVES = [
    _e("MP", "Maths 1", "SUJETS-2025/MATHS/Maths-MP-1.pdf"),
    _e("MP", "Maths 2", "SUJETS-2025/MATHS/Maths-MP-2.pdf"),
    _e("MP", "Physique 1", "SUJETS-2025/PHYSIQUE/Physique-MP-1.pdf"),
    _e("MP", "Physique 2", "SUJETS-2025/PHYSIQUE/Physique-MP-2.pdf"),
    _e("MP", "Chimie", "SUJETS-2025/CHIMIE/Chimie-MP.pdf"),
    _e("MP", "Informatique", "SUJETS-2025/INFO/Info-option-MP.pdf"),
    _e("MP", "Sciences industrielles", "SUJETS-2025/SI/MP/SI-MP.pdf"),
    _e("MPI", "Maths 1", "SUJETS-2025/MATHS/Maths-MPI-1.pdf"),
    _e("MPI", "Maths 2", "SUJETS-2025/MATHS/Maths-MPI-2.pdf"),
    _e("MPI", "Physique 1", "SUJETS-2025/PHYSIQUE/Physique-MPI-1.pdf"),
    _e("MPI", "Physique 2", "SUJETS-2025/PHYSIQUE/Physique-MPI-2.pdf"),
    _e("MPI", "Informatique 1", "SUJETS-2025/INFO/Info-1-MPI.pdf"),
    _e("MPI", "Informatique 2", "SUJETS-2025/INFO/Info-2-MPI.pdf"),
    _e("PC", "Maths 1", "SUJETS-2025/MATHS/Maths-PC-1.pdf"),
    _e("PC", "Maths 2", "SUJETS-2025/MATHS/Maths-PC-2.pdf"),
    _e("PC", "Physique 1", "SUJETS-2025/PHYSIQUE/Physique-PC-1.pdf"),
    _e("PC", "Physique 2", "SUJETS-2025/PHYSIQUE/Physique-PC-2.pdf"),
    _e("PC", "Chimie", "SUJETS-2025/CHIMIE/Chimie-PC.pdf"),
    _e("PSI", "Maths 1", "SUJETS-2025/MATHS/Maths-PSI-1.pdf"),
    _e("PSI", "Maths 2", "SUJETS-2025/MATHS/Maths-PSI-2.pdf"),
    _e("PSI", "Physique 1", "SUJETS-2025/PHYSIQUE/Physique-PSI-1.pdf"),
    _e("PSI", "Physique 2", "SUJETS-2025/PHYSIQUE/Physique-PSI-2.pdf"),
    _e("PSI", "Chimie", "SUJETS-2025/CHIMIE/Chimie-PSI.pdf"),
    _e("PSI", "Sciences industrielles", "SUJETS-2025/SI/PSI/SI-PSI.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "SUJETS-2025/INFO/Info-MP-PC-PSI.pdf"),
    _e("MP-MPI-PC-PSI", "Français", "SUJETS-2025/FRANÇAIS/Francais.pdf"),
    _e("MP-MPI-PC-PSI", "Langue vivante", "SUJETS-2025/LANGUES/Langues.pdf"),
]
