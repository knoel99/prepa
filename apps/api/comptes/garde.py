"""Garde de démarrage : gunicorn refuse un rôle Postgres superuser."""

from __future__ import annotations

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import connection


def refuser_superuser_runtime() -> None:
    if settings.DEBUG or connection.vendor != "postgresql":
        return
    from .postgres import est_superuser

    if est_superuser(connection):
        raise ImproperlyConfigured(
            "Le rôle Postgres du process web est superuser. "
            "Utiliser DATABASE_URL_RUNTIME (bellecopie_runtime)."
        )
