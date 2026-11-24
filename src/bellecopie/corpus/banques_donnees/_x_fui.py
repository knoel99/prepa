"""Écrits des deux sessions de la filière universitaire internationale de l’X.

La garde emploie « formation francophone ». L’index de l’X nomme la rubrique
« Filière Universitaire Internationale - Formation française ».
https://www.polytechnique.edu/admission-cycle-ingenieur/sujets-et-rapports
"""

from ..banques import EpreuveExterne

_DOCUMENTS = "https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content"


def ecrit(annee: int, session: int, matiere: str, document: str) -> EpreuveExterne:
    return EpreuveExterne("X", f"FUI FF {session}", matiere, annee, f"{_DOCUMENTS}/{document}")
