"""Contrôles Django du stockage documentaire (R2 sans secret = erreur de config)."""

from __future__ import annotations

from django.conf import settings
from django.core.checks import Error, Tags, register

from .document_store import variables_r2_manquantes


@register(Tags.security)
def verifier_stockage_r2(app_configs, **kwargs):
    """En mode `r2`, les quatre variables d'accès doivent être posées."""
    if settings.DOCUMENT_STORAGE != "r2":
        return []
    manquants = variables_r2_manquantes()
    if not manquants:
        return []
    return [
        Error(
            "DOCUMENT_STORAGE=r2 mais la configuration R2 est incomplète.",
            hint="Définir " + ", ".join(manquants) + ".",
            id="catalog.E001",
        )
    ]
