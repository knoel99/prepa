"""Règles de lecture d'une fiche, sans requête SQL.

Une seule définition, partagée par les sérialiseurs, le filtre « Documents » et
l'instantané : URL officielle (stockée, sinon registre), sujet et rapport
disponibles, nombre de copies affichées.
"""

from __future__ import annotations

from typing import Literal

from bellecopie.corpus.urls import urls_epreuve

from .cles import assembler
from .presence import PresenceDocuments

Role = Literal["sujet", "rapport"]


def url_officielle(epreuve, role: Role) -> str | None:
    """URL stockée sur la fiche, sinon celle du registre, sinon ``None``."""
    stockee = epreuve.sujet_url if role == "sujet" else epreuve.rapport_url
    if stockee:
        return stockee
    sujet, rapport = urls_epreuve(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee)
    return (sujet if role == "sujet" else rapport) or None


def document_disponible(epreuve, presence: PresenceDocuments, role: Role) -> bool:
    """Drapeau stocké, URL officielle résolue, ou Markdown / PDF hébergé."""
    if role == "sujet":
        stocke, md, pdf = epreuve.has_sujet, presence.sujet_md, presence.sujet_pdf
    else:
        stocke, md, pdf = epreuve.has_rapport, presence.rapport_md, presence.rapport_pdf
    return bool(stocke or url_officielle(epreuve, role) or md or pdf)


def nombre_copies(publiees: int, epreuve, presence: PresenceDocuments) -> int:
    """Copies publiées en base, sinon le nombre de variantes enregistrées.

    Sans ligne publiée et sans liste, un fichier plat ``copies/<slug>.*``
    compte pour 1.
    """
    if publiees:
        return int(publiees)
    variantes = assembler(list(epreuve.cles_copies or []))
    if variantes:
        return len(variantes)
    return 1 if presence.copie_md or presence.copie_pdf else 0
