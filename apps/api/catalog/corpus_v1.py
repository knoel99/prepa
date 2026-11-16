"""Résolution des URL officielles d'une épreuve.

Les URL stockées sur ``ExamContext`` priment. À défaut, repli sur le manifeste
(``bellecopie.corpus.urls``), pour les lignes créées avant l'ingestion des URL.
"""

from __future__ import annotations

from bellecopie.corpus.urls import urls_epreuve


def urls_officielles(concours: str, filiere: str, matiere: str, annee: int) -> tuple[str, str]:
    """`(sujet_url, rapport_url)` — chaînes vides si le manifeste n'a pas d'URL."""
    sujet, rapport = urls_epreuve(concours, filiere, matiere, annee)
    return sujet or "", rapport or ""
