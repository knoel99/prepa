"""Compteur journalier des appels OpenRouter.

Une ligne par jour et par portée (le site, ou un compte). La table est nommée
``auth_`` pour suivre les autres tables du schéma ``auth`` sur Postgres.
"""

from __future__ import annotations

from django.db import models


class ConsommationJour(models.Model):
    jour = models.DateField()
    portee = models.CharField(max_length=16)
    compte = models.CharField(max_length=64, blank=True, default="")
    appels = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "auth_ia_gratuite_jour"
        constraints = [
            models.UniqueConstraint(
                fields=("jour", "portee", "compte"),
                name="auth_ia_gratuite_jour_unique",
            )
        ]
