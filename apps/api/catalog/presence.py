"""Présence des PDF et Markdown d'une épreuve dans le store (disque ou R2).

Les drapeaux du catalogue ne sont pas des colonnes : ils décrivent des clés
canoniques (`annales/<slug>/sujet.md`, `copies/<slug>.pdf`, …). Un inventaire
par préfixe, mis en cache, évite un HEAD par épreuve.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

from django.conf import settings
from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured

from .document_store import StockageIndisponible, get_document_store

logger = logging.getLogger(__name__)

_CACHE_SUCCES = 60
_CACHE_ECHEC = 15
_PREFIXES = ("annales", "copies")


@dataclass(frozen=True)
class PresenceDocuments:
    """Fichiers réellement listés. Tout est faux si le store ne répond pas."""

    sujet_md: bool = False
    sujet_pdf: bool = False
    rapport_md: bool = False
    rapport_pdf: bool = False
    copie_md: bool = False
    copie_pdf: bool = False


def _cle_cache() -> str:
    if settings.DOCUMENT_STORAGE == "r2":
        return f"catalog.documents.r2.{settings.R2_BUCKET}"
    return f"catalog.documents.local.{settings.BELLECOPIE_DOCUMENTS_DIR}"


def cles_publiees() -> frozenset[str]:
    """Clés `annales/` et `copies/` du store. Ensemble vide si le stockage est en panne."""
    cle = _cle_cache()
    trouve = cache.get(cle)
    if isinstance(trouve, frozenset):
        return trouve
    try:
        store = get_document_store()
        cles: set[str] = set()
        for prefixe in _PREFIXES:
            cles |= store.lister(prefixe)
    except (ImproperlyConfigured, StockageIndisponible) as exc:
        logger.warning("inventaire des documents indisponible (%s)", type(exc).__name__)
        vide: frozenset[str] = frozenset()
        cache.set(cle, vide, _CACHE_ECHEC)
        return vide
    resultat = frozenset(cles)
    cache.set(cle, resultat, _CACHE_SUCCES)
    return resultat


def _present(cles: frozenset[str], *candidats: str) -> bool:
    return any(candidat in cles for candidat in candidats)


def presence_pour(slug: str, cles: frozenset[str]) -> PresenceDocuments:
    """Drapeaux d'une épreuve. Une clé d'une autre épreuve ne compte pas."""

    def annale(role: str, ext: str) -> str:
        return f"annales/{slug}/{role}.{ext}"

    def copie(ext: str) -> str:
        return f"copies/{slug}.{ext}"

    return PresenceDocuments(
        sujet_md=_present(cles, annale("sujet", "md"), annale("sujet", "markdown")),
        sujet_pdf=_present(cles, annale("sujet", "pdf")),
        rapport_md=_present(cles, annale("rapport", "md"), annale("rapport", "markdown")),
        rapport_pdf=_present(cles, annale("rapport", "pdf")),
        copie_md=_present(cles, copie("md"), copie("markdown")),
        copie_pdf=_present(cles, copie("pdf")),
    )
