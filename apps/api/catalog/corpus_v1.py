"""Filtre de lecture V1 et résolution des URL officielles.

Les URL stockées sur `ExamContext` priment. À défaut, repli sur le manifeste
(`bellecopie.corpus.urls`), pour les lignes créées avant l'ingestion V1.
"""

from __future__ import annotations

from bellecopie.corpus.urls import urls_epreuve
from bellecopie.corpus.v1 import CONCOURS, FILIERE, MATIERE

__all__ = ["CONCOURS", "FILIERE", "MATIERE", "filtrer_v1", "urls_officielles"]


def filtrer_v1(qs):
    """Restreint un queryset `ExamContext` au corpus V1."""
    return qs.filter(
        concours__in=CONCOURS,
        filiere__iexact=FILIERE,
        matiere__iexact=MATIERE,
    )


def urls_officielles(concours: str, filiere: str, matiere: str, annee: int) -> tuple[str, str]:
    """`(sujet_url, rapport_url)` — chaînes vides si le manifeste n'a pas d'URL."""
    sujet, rapport = urls_epreuve(concours, filiere, matiere, annee)
    return sujet or "", rapport or ""
