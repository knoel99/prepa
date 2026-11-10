from __future__ import annotations

from django.apps import AppConfig


class DepotsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "depots"
    verbose_name = "Dépôts de copies (supprimée)"
