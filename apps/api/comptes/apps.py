from __future__ import annotations

from django.apps import AppConfig


class ComptesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "comptes"
    verbose_name = "Comptes"

    def ready(self) -> None:
        from django.db.models.signals import post_migrate

        from . import checks  # noqa: F401
        from .postgres import deplacer_tables_et_droits

        # Idempotent : rattrape une table née dans le mauvais schéma après migrate.
        post_migrate.connect(
            deplacer_tables_et_droits,
            dispatch_uid="comptes.deplacer_tables_et_droits",
        )
