"""Le process web ne doit pas tourner en superuser Postgres."""

from __future__ import annotations

from django.conf import settings
from django.core.checks import Error, Tags, register
from django.db import connection


@register(Tags.security, deploy=True)
def verifier_pas_superuser(app_configs, **kwargs):
    if settings.DEBUG or connection.vendor != "postgresql":
        return []
    from .postgres import est_superuser

    if not est_superuser(connection):
        return []
    return [
        Error(
            "Le rôle Postgres du process est superuser.",
            hint=(
                "Le process web prend DATABASE_URL_RUNTIME (rôle bellecopie_runtime). "
                "Les migrations restent sur le propriétaire de la base."
            ),
            id="comptes.E001",
        )
    ]
