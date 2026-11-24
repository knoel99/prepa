"""Provenance publique des corrigés déposés sur GitHub."""

from __future__ import annotations

import json
import re
from datetime import date

from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured

from .document_store import (
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    StockageIndisponible,
    get_document_store,
)

_DOSSIER = re.compile(r"\d{4}/[a-z0-9][a-z0-9-]*/[a-z0-9][a-z0-9_-]*")


def lire_historique(slug: str) -> dict[str, str | None] | None:
    """Lit uniquement les champs de provenance publiables de la fiche."""
    cle = f"corriges/{slug}/meta.json"
    cache_cle = f"historique-corrige:{slug}"
    valeur = cache.get(cache_cle)
    if valeur is not None:
        return valeur or None
    valeur = _lire(cle)
    # `{}` marque l'absence en cache : sans lui, chaque visite relirait R2. Absence
    # gardée 60 s seulement, comme le cache des pages Next, pour qu'un meta.json
    # tout juste publié apparaisse vite.
    cache.set(cache_cle, valeur or {}, timeout=300 if valeur else 60)
    return valeur


def _lire(cle: str) -> dict[str, str | None] | None:
    try:
        meta = json.loads(get_document_store().lire_texte(cle))
        historique = meta.get("historique") if isinstance(meta, dict) else None
        dossier = historique.get("dossier") if isinstance(historique, dict) else None
        if not isinstance(dossier, str) or _DOSSIER.fullmatch(dossier) is None:
            return None
    except (
        CleInvalide,
        DocumentIllisible,
        DocumentIntrouvable,
        ImproperlyConfigured,
        StockageIndisponible,
        OSError,
        json.JSONDecodeError,
    ):
        return None
    try:
        jour = date.fromisoformat(historique.get("date")).isoformat()
    except (TypeError, ValueError):
        jour = None
    modele = historique.get("modele")
    valeur = {
        "dossier": dossier,
        "date": jour,
        "modele": modele if isinstance(modele, str) else None,
    }
    return valeur
