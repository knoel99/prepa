"""Assistant des fichiers `mines_<annee>.py` (Concours Commun Mines-Ponts, sessions ≤ 2025)."""

from __future__ import annotations

from urllib.parse import quote

from ..banques import EpreuveExterne


def mines(
    annee: int, filiere: str, matiere: str, archive: str, membre: str, rapport: str | None
) -> EpreuveExterne:
    """Épreuve dont le sujet n'est publié que dans l'archive annuelle de la banque.

    concoursminesponts.fr/annales/ ne propose, pour 2015–2025, qu'un `.zip` par session :
    le sujet est le membre `membre` de `archive` (`…/2024.zip#2024/Maths/Maths-MP-1.pdf`,
    chemin percent-encodé ; `a.zip#b.zip#c.pdf` pour une archive imbriquée), que
    `corpus.download` sait extraire. Le rapport de jury est un document commun à toutes
    les épreuves de la session (plus de 100 pages : en extraire la section de l'épreuve).
    """
    fragment = "#".join(quote(partie, safe="/") for partie in membre.split("#"))
    return EpreuveExterne("Mines-Ponts", filiere, matiere, annee, f"{archive}#{fragment}", rapport)
