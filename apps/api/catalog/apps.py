from __future__ import annotations

from django.apps import AppConfig


class CatalogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "catalog"
    verbose_name = "Catalogue d'annales et copies IA"

    def ready(self) -> None:
        from . import checks  # noqa: F401


# pin-redeploy after reversing accidental dry merge (fa247ba)
