"""Tuteur conversationnel (plan payant) : conversations et messages.

Une **Conversation** appartient à un élève et peut être ancrée sur une `ExamContext` du
catalogue (contexte : concours, matière, filière → prompt système du tuteur). Chaque
**Message** porte son rôle (élève / tuteur) et, pour les réponses du tuteur, le nombre de
jetons débité — le métrage reste traçable au fil du dialogue.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models


class Conversation(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="conversations"
    )
    epreuve = models.ForeignKey(
        "catalog.ExamContext",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="conversations",
    )
    titre = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return self.titre or f"Conversation {self.pk} de {self.user}"


class Message(models.Model):
    ELEVE = "user"
    TUTEUR = "assistant"
    ROLES = [(ELEVE, "Élève"), (TUTEUR, "Tuteur")]

    conversation = models.ForeignKey(
        Conversation, on_delete=models.CASCADE, related_name="messages"
    )
    role = models.CharField(max_length=16, choices=ROLES)
    contenu = models.TextField()
    jetons = models.PositiveIntegerField(default=0)  # débit du tour (0 côté élève)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"[{self.get_role_display()}] {self.contenu[:40]}"
