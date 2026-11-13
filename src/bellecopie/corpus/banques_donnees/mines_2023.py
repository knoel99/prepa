"""Concours Commun Mines-Ponts, session 2023 : 27 épreuves écrites.

Sujets : archive officielle de la session, liée depuis concoursminesponts.fr/annales/ ; chaque
membre a été ouvert et sa page de garde contrôlée (« A2023 – MATH I MP », « … – SI PSI »).
Les documents réponse et annexes de SI restent dans l'archive, à côté de l'énoncé.
Rapport de jury : document commun à toutes les épreuves (149 pages, au-delà
des 100 pages de l'API PDF : pour un niveau `jury`, en extraire la section). Sections :
Mathématiques p. 8, Physique p. 17, Chimie p. 28, Informatique p. 33, Sciences industrielles
p. 42, Français p. 48, Langues vivantes p. 52 ; annexes par épreuve p. 73–149.
"""

from ._mines import mines

_ZIP = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/07/2023.zip"
_RAPPORT = "https://wordpress.concoursminesponts.fr/wp-content/uploads/2024/09/2023_Rapport-Final-Ecrit.pdf"


def _e(filiere: str, matiere: str, membre: str):
    return mines(2023, filiere, matiere, _ZIP, membre, _RAPPORT)


EPREUVES = [
    _e("MP", "Maths 1", "Sujets-2023/Maths-MP-1.pdf"),
    _e("MP", "Maths 2", "Sujets-2023/Maths-MP-2.pdf"),
    _e("MP", "Physique 1", "Sujets-2023/Physique-MP-1.pdf"),
    _e("MP", "Physique 2", "Sujets-2023/Physique-MP-2.pdf"),
    _e("MP", "Chimie", "Sujets-2023/Chimie-MP.pdf"),
    _e("MP", "Informatique", "Sujets-2023/Info-option-MP.pdf"),
    # page de garde sans bandeau « A2023 » : énoncé du dossier SI-MP-2023.
    _e("MP", "Sciences industrielles", "Sujets-2023/SI/SI-MP-2023/MP.pdf"),
    _e("MPI", "Maths 1", "Sujets-2023/Maths-MPI-1.pdf"),
    _e("MPI", "Maths 2", "Sujets-2023/Maths-MPI-2.pdf"),
    _e("MPI", "Physique 1", "Sujets-2023/Physique-MPI-1.pdf"),
    _e("MPI", "Physique 2", "Sujets-2023/Physique-MPI-2.pdf"),
    _e("MPI", "Informatique 1", "Sujets-2023/Informatique-MPI-1.pdf"),
    _e("MPI", "Informatique 2", "Sujets-2023/Informatique-MPI-2.pdf"),
    _e("PC", "Maths 1", "Sujets-2023/Maths-PC-1.pdf"),
    _e("PC", "Maths 2", "Sujets-2023/Maths-PC-2.pdf"),
    _e("PC", "Physique 1", "Sujets-2023/Physique-PC-1.pdf"),
    _e("PC", "Physique 2", "Sujets-2023/Physique-PC-2.pdf"),
    _e("PC", "Chimie", "Sujets-2023/Chimie-PC.pdf"),
    _e("PSI", "Maths 1", "Sujets-2023/Maths-PSI-1.pdf"),
    _e("PSI", "Maths 2", "Sujets-2023/Maths-PSI-2.pdf"),
    _e("PSI", "Physique 1", "Sujets-2023/Physique-PSI-1.pdf"),
    _e("PSI", "Physique 2", "Sujets-2023/Physique-PSI-2.pdf"),
    _e("PSI", "Chimie", "Sujets-2023/Chimie-PSI.pdf"),
    _e("PSI", "Sciences industrielles", "Sujets-2023/SI/SI-PSI-2023/PSI.pdf"),
    _e("MP-PC-PSI", "Informatique commune", "Sujets-2023/Informatique-MP-PC-PSI.pdf"),
    _e("MP-MPI-PC-PSI", "Français", "Sujets-2023/Francais.pdf"),
    _e("MP-MPI-PC-PSI", "Langue vivante", "Sujets-2023/Langues.pdf"),
]
