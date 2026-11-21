"""Tables des discussions et de « Modifier un passage », retirées du site.

Gardées jusqu'à l'export du propriétaire ; aucun code ne les lit ni ne les écrit.
Procédure : docs/POSTGRES-ET-EXPORT.md. Un fil vise une épreuve par son slug, sans
clé étrangère : il ne bloque la suppression d'aucune fiche. Préfixe `discussion_` :
schéma Postgres `catalogue`.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils import timezone

TITRE_MAX = 200
ANCRE_MAX = 500
BLOCS_MAX = 8_000


class DiscussionThread(models.Model):
    epreuve_slug = models.SlugField(max_length=160)
    titre = models.CharField(max_length=TITRE_MAX)
    ancre_question = models.CharField(max_length=ANCRE_MAX, blank=True, default="")
    blocs = models.CharField(max_length=BLOCS_MAX, blank=True, default="")
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="discussion_threads",
    )
    cree_a = models.DateTimeField(default=timezone.now)
    dernier_message_a = models.DateTimeField(default=timezone.now)
    soft_deleted = models.BooleanField(default=False)
    masque = models.BooleanField(default=False)

    class Meta:
        db_table = "discussion_thread"
        ordering = ["-dernier_message_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-dernier_message_a"],
                name="discussion_thread_epreuve",
            ),
            models.Index(
                fields=["epreuve_slug", "ancre_question"],
                name="discussion_thread_ancre",
            ),
        ]
        verbose_name = "fil de discussion"
        verbose_name_plural = "fils de discussion"


class DiscussionMessage(models.Model):
    thread = models.ForeignKey(
        DiscussionThread,
        on_delete=models.CASCADE,
        related_name="messages",
    )
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="discussion_messages",
    )
    corps = models.TextField()
    cree_a = models.DateTimeField(default=timezone.now)
    soft_deleted = models.BooleanField(default=False)
    signale = models.BooleanField(default=False)

    class Meta:
        db_table = "discussion_message"
        ordering = ["cree_a", "id"]
        indexes = [
            models.Index(fields=["thread", "cree_a"], name="discussion_message_fil"),
            models.Index(fields=["signale", "soft_deleted"], name="discussion_message_signale"),
        ]
        verbose_name = "message de discussion"
        verbose_name_plural = "messages de discussion"


class ModificationHumaine(models.Model):
    epreuve_slug = models.SlugField(max_length=160)
    blocs = models.CharField(max_length=BLOCS_MAX)
    contenu = models.TextField()
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="modifications_humaines",
    )
    cree_a = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = "discussion_modification"
        ordering = ["-cree_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-cree_a"],
                name="discussion_modif_epreuve",
            ),
        ]
        verbose_name = "modification humaine"
        verbose_name_plural = "modifications humaines"
