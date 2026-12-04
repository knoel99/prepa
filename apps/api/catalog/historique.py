"""Provenance publique des corrigés déposés sur GitHub."""

from __future__ import annotations

import json
import re
from datetime import date, datetime

from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured

from bellecopie.provenance import signature_contribution

from .document_store import (
    CleInvalide,
    DocumentIllisible,
    DocumentIntrouvable,
    StockageIndisponible,
    get_document_store,
)

_DOSSIER = re.compile(r"\d{4}/[a-z0-9][a-z0-9-]*/[a-z0-9][a-z0-9_-]*")


_ROLES_MODIFICATIONS = {
    "autocontrole": "Autocontrôle avec modifications",
    "production_figures": "Production de figures",
}


def lire_historique(slug: str) -> dict[str, object] | None:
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


def _lire(cle: str) -> dict[str, object] | None:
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
    valeur: dict[str, object] = {
        "dossier": dossier,
        "date": jour,
        "modele": modele if isinstance(modele, str) else None,
    }
    couverture = meta.get("couverture")
    if isinstance(couverture, dict):
        omissions = couverture.get("questions_non_traitees") or couverture.get(
            "questions_partiellement_traitees"
        )
        couverture = "partiel" if omissions else couverture.get("statut")
    if isinstance(couverture, str) and couverture.strip().casefold() in {"partiel", "partielle"}:
        valeur["couverture"] = "partiel"
    journal = meta.get("contributions")
    if isinstance(journal, list):
        interventions = []
        for entree in journal:
            if not isinstance(entree, dict):
                continue
            phase = entree.get("phase")
            if not isinstance(phase, str) or not phase:
                continue
            if entree.get("modifications") is not True and phase not in (
                "redaction",
                "relecture_corrige",
                "revision",
                "retouches",
            ):
                continue
            champs = ("modele", "famille_modele", "effort", "vitesse")
            signature = {
                **entree,
                **{c: v if isinstance(v := entree.get(c), str) else None for c in champs},
            }
            libelle = " · ".join(
                signature_contribution(signature, nom_phase=_ROLES_MODIFICATIONS.get(phase))
            )
            try:
                jour_intervention = datetime.fromisoformat(entree.get("date")).date().isoformat()
            except (TypeError, ValueError):
                jour_intervention = None
            auteurs = dict.fromkeys(
                nom.strip()
                for nom in (entree.get("agent"), entree.get("session"))
                if isinstance(nom, str) and nom.strip()
            )
            interventions.append(
                {
                    "signature": libelle,
                    "date": jour_intervention,
                    "session": " / ".join(auteurs) or None,
                }
            )
        if interventions:
            derniere = interventions[-1]
            valeur["signature"] = derniere["signature"]
            valeur["date_signature"] = derniere["date"]
            valeur["interventions"] = interventions
    return valeur
