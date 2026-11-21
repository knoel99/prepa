"""Tables des comptes retirés, gardées jusqu'à l'export du propriétaire.

Aucun code ne les lit ni ne les écrit. Procédure d'export puis de suppression :
docs/POSTGRES-ET-EXPORT.md. Préfixe `auth_` : schéma Postgres `auth`.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models


class IdentiteExterne(models.Model):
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
        db_table = "auth_identite_externe"
        constraints = [
            models.UniqueConstraint(
                fields=["fournisseur", "emetteur", "identifiant_client", "sujet"],
                name="auth_identite_externe_sujet_unique",
            )
        ]


class JetonVerificationEmail(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jetons_verification_email",
    )
    empreinte = models.CharField(max_length=64, unique=True)
    email = models.EmailField()
    cree_le = models.DateTimeField(auto_now_add=True)
    expire_le = models.DateTimeField()
    utilise_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "auth_jeton_verification_email"


class VerificationEmail(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="verification_email",
    )
    email = models.EmailField()
    confirmee_le = models.DateTimeField()

    class Meta:
        db_table = "auth_verification_email"


class JetonReinitialisation(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jetons_reinitialisation",
    )
    empreinte = models.CharField(max_length=64, unique=True)
    email = models.EmailField()
    cree_le = models.DateTimeField(auto_now_add=True)
    expire_le = models.DateTimeField()
    utilise_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "auth_jeton_reinitialisation"
