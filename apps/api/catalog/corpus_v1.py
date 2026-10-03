"""Lecture du catalogue publié et résolution des URL officielles.

Les URL stockées sur ``ExamContext`` priment. À défaut, repli sur le manifeste
(``bellecopie.corpus.urls``), pour les lignes créées avant l'ingestion des URL.

``filtrer_v1`` ne restreint plus la lecture à Maths A, X / X-ENS, MP. La liste,
le détail et les redirections renvoient les épreuves ingérées, y compris les
autres banques et le semis ``Démo``. Un queryset vide le reste.
"""

from __future__ import annotations

from bellecopie.corpus.urls import urls_epreuve
from bellecopie.corpus.v1 import CONCOURS, FILIERE, MATIERE

__all__ = ["CONCOURS", "CONCOURS_DEMO", "FILIERE", "MATIERE", "filtrer_v1", "urls_officielles"]

# Semis local (`seed_demo`) : lisible sur le front, comme les autres lignes.
CONCOURS_DEMO = "Démo"


def filtrer_v1(qs):
    """Toutes les épreuves publiées (banques ingérées et semis Démo)."""
    return qs


def urls_officielles(concours: str, filiere: str, matiere: str, annee: int) -> tuple[str, str]:
    """`(sujet_url, rapport_url)` — chaînes vides si le manifeste n'a pas d'URL."""
    sujet, rapport = urls_epreuve(concours, filiere, matiere, annee)
    return sujet or "", rapport or ""
