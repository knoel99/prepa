from __future__ import annotations

from django.apps import AppConfig


class CatalogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "catalog"
    verbose_name = "Catalogue d'annales et copies IA"

    def ready(self) -> None:
        from django.db.models.signals import post_migrate

        from . import checks  # noqa: F401
        from .postgres import deplacer_tables_et_droits

        # Idempotent : range dans son schéma toute table créée par migrate.
        # sender : un seul passage par migrate, pas un par application.
        post_migrate.connect(
            deplacer_tables_et_droits,
            sender=self,
            dispatch_uid="catalog.deplacer_tables_et_droits",
        )
