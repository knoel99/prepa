"""Identité externe : le sujet du fournisseur, pas l'e-mail, est la clé stable."""

from __future__ import annotations

from django.conf import settings
from django.db import models


class IdentiteExterne(models.Model):
    """Lien entre un compte local et un sujet déjà vérifié chez un fournisseur.

    L'e-mail n'est pas une clé : un même e-mail peut changer de propriétaire.
    Le rattachement à un compte mot de passe existant n'est pas décidé ici.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="identites_externes",
    )
    fournisseur = models.CharField(max_length=16)
    emetteur = models.CharField(max_length=200)
    identifiant_client = models.CharField(max_length=200)
    sujet = models.CharField(max_length=255)
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Préfixe auth_ : le schéma Postgres `auth` (voir comptes.postgres).
        db_table = "auth_identite_externe"
        constraints = [
            models.UniqueConstraint(
                fields=["fournisseur", "emetteur", "identifiant_client", "sujet"],
                name="auth_identite_externe_sujet_unique",
            )
        ]
