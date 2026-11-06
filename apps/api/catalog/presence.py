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
_PREFIXES = ("annales", "copies", "corriges")


@dataclass(frozen=True)
class PresenceDocuments:
    """Fichiers réellement listés. Tout est faux si le store ne répond pas."""

    sujet_md: bool = False
    sujet_pdf: bool = False
    rapport_md: bool = False
    rapport_pdf: bool = False
    copie_md: bool = False
    copie_pdf: bool = False
    # Exports d'un corrigé publié (`bellecopie exporter-corriges`) : PDF et source LaTeX.
    corrige_brut_pdf: bool = False
    corrige_brut_tex: bool = False
    corrige_guide_pdf: bool = False
    corrige_guide_tex: bool = False
    # Sujet transcrit en LaTeX : `annales/<slug>/sujet.tex` (le PDF officiel reste affiché).
    sujet_tex: bool = False


def _cle_cache() -> str:
    if settings.DOCUMENT_STORAGE == "r2":
        return f"catalog.documents.r2.{settings.R2_BUCKET}"
    return f"catalog.documents.local.{settings.BELLECOPIE_DOCUMENTS_DIR}"


def cles_publiees() -> frozenset[str]:
    """Clés `annales/`, `copies/` et `corriges/` du store.

    Ensemble vide si le stockage est en panne.
    """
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


def presence_pour(
    slug: str,
    cles: frozenset[str],
    *,
    segments: tuple[str, str, str, str] | None = None,
    cles_copies: list[str] | None = None,
    cles_annales: list[str] | None = None,
) -> PresenceDocuments:
    """Drapeaux d'une épreuve. Une clé d'une autre épreuve ne compte pas.

    Sujet et rapport : l'ancienne clé ``annales/<slug>/…`` et la clé
    ``annales/<concours>/<filiere>/<matiere>/<annee>/…``. Copies : les clés
    stockées sur l'épreuve si la liste est remplie ; sinon la clé plate
    ``copies/<slug>.<ext>``, tant que le déplacement n'a pas eu lieu.
    """

    stockees = tuple(cle for cle in (cles_annales or []) if isinstance(cle, str))

    def annale(role: str, ext: str) -> tuple[str, ...]:
        candidats = [f"annales/{slug}/{role}.{ext}"]
        if segments is not None:
            concours, filiere, matiere, annee = segments
            candidats.append(f"annales/{concours}/{filiere}/{matiere}/{annee}/{role}.{ext}")
        candidats.extend(cle for cle in stockees if cle.endswith(f"/{role}.{ext}"))
        return tuple(candidats)

    copie_md, copie_pdf = _copies(slug, cles, cles_copies)
    return PresenceDocuments(
        sujet_md=_present(cles, *annale("sujet", "md"), *annale("sujet", "markdown")),
        sujet_pdf=_present(cles, *annale("sujet", "pdf")),
        rapport_md=_present(cles, *annale("rapport", "md"), *annale("rapport", "markdown")),
        rapport_pdf=_present(cles, *annale("rapport", "pdf")),
        copie_md=copie_md,
        copie_pdf=copie_pdf,
        corrige_brut_pdf=f"corriges/{slug}/brut.pdf" in cles,
        corrige_brut_tex=f"corriges/{slug}/brut.tex" in cles,
        corrige_guide_pdf=f"corriges/{slug}/guide.pdf" in cles,
        corrige_guide_tex=f"corriges/{slug}/guide.tex" in cles,
        sujet_tex=f"annales/{slug}/sujet.tex" in cles,
    )


def _copies(
    slug: str,
    cles: frozenset[str],
    cles_copies: list[str] | None,
) -> tuple[bool, bool]:
    """Présence Markdown et PDF. La liste stockée prime sur la clé plate."""
    if cles_copies:
        md = pdf = False
        for cle in cles_copies:
            if not isinstance(cle, str) or cle not in cles:
                continue
            suffixe = cle.rsplit(".", 1)[-1].lower()
            if suffixe in {"md", "markdown"}:
                md = True
            elif suffixe == "pdf":
                pdf = True
        return md, pdf
    return (
        _present(cles, f"copies/{slug}.md", f"copies/{slug}.markdown"),
        _present(cles, f"copies/{slug}.pdf"),
    )
