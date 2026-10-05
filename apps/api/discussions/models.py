"""Discussions rattachées à une épreuve : des fils, et des messages dans chaque fil.

Le fil vise une épreuve par son slug (`ExamContext.slug`), pas par clé étrangère :
le catalogue est réaligné sur R2 par le sync du process web, et un fil ne doit pas
disparaître si une ligne d'épreuve est recréée. La vue vérifie que le slug existe
à la création.

Rien n'est effacé par l'API. Un auteur ou un membre du staff pose `soft_deleted` ;
le contenu reste en base pour la modération. `signale` est réservé au staff.
Si un compte est supprimé, ses fils et messages restent, sans auteur
(`auteur_id` à NULL).

Tables `discussion_thread` et `discussion_message` : le préfixe `discussion_`
les range dans le schéma Postgres `catalogue` (voir `comptes.postgres`).
"""

from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils import timezone

TITRE_MAX = 200
CORPS_MAX = 10_000


class DiscussionThread(models.Model):
    """Un fil de discussion sur une épreuve."""

    epreuve_slug = models.SlugField(max_length=160)
    titre = models.CharField(max_length=TITRE_MAX)
    auteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="discussion_threads",
    )
    cree_a = models.DateTimeField(default=timezone.now)
    # Date du dernier message visible ou non : tri des fils, pas un audit.
    dernier_message_a = models.DateTimeField(default=timezone.now)
    soft_deleted = models.BooleanField(default=False)

    class Meta:
        db_table = "discussion_thread"
        ordering = ["-dernier_message_a", "-id"]
        indexes = [
            models.Index(
                fields=["epreuve_slug", "-dernier_message_a"],
                name="discussion_thread_epreuve",
            ),
        ]
        verbose_name = "fil de discussion"
        verbose_name_plural = "fils de discussion"

    def __str__(self) -> str:
        return f"{self.epreuve_slug} — {self.titre}"


class DiscussionMessage(models.Model):
    """Un message dans un fil. Le premier message est posté avec le fil."""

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
    # Modération : posé et lu par le staff seulement, jamais exposé au public.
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

    def __str__(self) -> str:
        return f"Message {self.pk} du fil {self.thread_id}"
