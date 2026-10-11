from __future__ import annotations

from django.apps import AppConfig


class ComptesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "comptes"
    verbose_name = "Comptes"

    def ready(self) -> None:
        from django.conf import settings
        from django.db.models.signals import post_migrate

        from . import checks  # noqa: F401
        from .postgres import deplacer_tables_et_droits
        from .stripe_reglages import journaliser_mode

        # Après la config des journaux : le mode, jamais la clé.
        journaliser_mode(getattr(settings, "STRIPE_MODE", "test"))

        # Idempotent : rattrape une table née dans le mauvais schéma après migrate.
        post_migrate.connect(
            deplacer_tables_et_droits,
            dispatch_uid="comptes.deplacer_tables_et_droits",
        )
