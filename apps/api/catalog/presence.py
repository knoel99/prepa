"""Drapeaux de fichiers d'une épreuve, calculés sur un ensemble de clés.

Une colonne ``presence`` déjà écrite par la synchro est lue telle quelle.
Une colonne nulle (jamais synchronisée) retombe sur l'inventaire du store,
pour ne pas afficher tous les fichiers comme absents avant le premier passage.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, replace

from django.conf import settings
from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured

from bellecopie.corpus.index import RAPPORTS_MP_REATTRIBUES

from .cles import segments_epreuve
from .document_store import StockageIndisponible, get_document_store

logger = logging.getLogger(__name__)

_CACHE_SUCCES = 60
_CACHE_ECHEC = 15
PREFIXES_PUBLIES = ("annales", "copies", "corriges", "apercus/sujets", "apercus/corriges")


@dataclass(frozen=True)
class PresenceDocuments:
    """Fichiers réellement listés. Tout est faux si le store ne répond pas."""

    sujet_md: bool = False
    sujet_pdf: bool = False
    rapport_md: bool = False
    rapport_pdf: bool = False
    copie_md: bool = False
    copie_pdf: bool = False
    # Exports d'un corrigé publié (scripts/exporter de corriges-concours) : PDF et LaTeX.
    corrige_brut_pdf: bool = False
    corrige_brut_tex: bool = False
    corrige_guide_pdf: bool = False
    corrige_guide_tex: bool = False
    # Sujet transcrit en LaTeX : `annales/<slug>/sujet.tex` (le PDF officiel reste affiché).
    sujet_tex: bool = False
    apercu_sujet: bool = False
    apercu_corrige: bool = False


def cle_apercu_sujet(slug: str) -> str:
    return f"apercus/sujets/{slug}.webp"


def dicter_presence(doc: PresenceDocuments) -> dict[str, bool]:
    """Forme stockée en base, une clé par drapeau."""
    return {cle: bool(getattr(doc, cle)) for cle in PresenceDocuments.__dataclass_fields__}


def lire_presence(brut) -> PresenceDocuments:
    """Colonne JSON déjà écrite. Les clés absentes valent faux."""
    data = brut if isinstance(brut, dict) else {}
    return PresenceDocuments(
        **{cle: bool(data.get(cle)) for cle in PresenceDocuments.__dataclass_fields__}
    )


def _cle_cache() -> str:
    if settings.DOCUMENT_STORAGE == "r2":
        return f"catalog.documents.r2.{settings.R2_BUCKET}"
    return f"catalog.documents.local.{settings.BELLECOPIE_DOCUMENTS_DIR}"


def cles_publiees() -> frozenset[str]:
    """Clés des documents et aperçus publiés dans le store.

    Utilisé seulement tant qu'une ligne n'a pas de ``presence``. Ensemble vide
    si le stockage est en panne.
    """
    cle = _cle_cache()
    trouve = cache.get(cle)
    if isinstance(trouve, frozenset):
        return trouve
    try:
        store = get_document_store()
        cles: set[str] = set()
        for prefixe in PREFIXES_PUBLIES:
            cles |= store.lister(prefixe)
    except (ImproperlyConfigured, StockageIndisponible) as exc:
        logger.warning("inventaire des documents indisponible (%s)", type(exc).__name__)
        vide: frozenset[str] = frozenset()
        cache.set(cle, vide, _CACHE_ECHEC)
        return vide
    resultat = frozenset(cles)
    cache.set(cle, resultat, _CACHE_SUCCES)
    return resultat


def aligner_presence(cles: frozenset[str], *, seulement_vides: bool = False) -> int:
    """Écrit les drapeaux qui diffèrent. Ne charge pas toutes les lignes d'un coup.

    ``seulement_vides`` ne regarde que les lignes jamais alignées (colonne nulle).
    """
    from catalog.models import ExamContext

    qs = ExamContext.objects.only(
        "id",
        "slug",
        "concours",
        "filiere",
        "matiere",
        "annee",
        "cles_copies",
        "cles_annales",
        "presence",
    )
    if seulement_vides:
        qs = qs.filter(presence__isnull=True)
    ecrits = 0
    for epreuve in qs.iterator(chunk_size=200):
        voulu = dicter_presence(
            presence_pour(
                epreuve.slug,
                cles,
                segments=segments_epreuve(
                    epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee
                ),
                cles_copies=list(epreuve.cles_copies or []),
                cles_annales=list(epreuve.cles_annales or []),
            )
        )
        actuel = (
            dicter_presence(lire_presence(epreuve.presence))
            if epreuve.presence is not None
            else None
        )
        if actuel == voulu:
            continue
        ExamContext.objects.filter(pk=epreuve.pk).update(presence=voulu)
        ecrits += 1
    return ecrits


def presence_de(epreuve, cles: frozenset[str]) -> PresenceDocuments:
    """Colonne déjà écrite, sinon drapeaux recalculés sur l'inventaire ``cles``."""
    if epreuve.presence is not None:
        presence = lire_presence(epreuve.presence)
    else:
        presence = presence_pour(
            epreuve.slug,
            cles,
            segments=segments_epreuve(
                epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee
            ),
            cles_copies=list(epreuve.cles_copies or []),
            cles_annales=list(epreuve.cles_annales or []),
        )
    if epreuve.slug in RAPPORTS_MP_REATTRIBUES:
        return replace(presence, rapport_md=False, rapport_pdf=False)
    return presence


def presence_fiche(epreuve) -> PresenceDocuments:
    """Drapeaux d'une fiche ; une colonne nulle relit l'inventaire (mis en cache)."""
    return presence_de(epreuve, cles_publiees() if epreuve.presence is None else frozenset())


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
        apercu_sujet=cle_apercu_sujet(slug) in cles,
        apercu_corrige=f"apercus/corriges/{slug}.webp" in cles,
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
