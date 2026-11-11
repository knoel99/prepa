from __future__ import annotations

from django.apps import AppConfig


class EntrainementConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "entrainement"
    verbose_name = "Sujets d'entraînement inédits (supprimée)"
