from __future__ import annotations

from catalog.models import ExamContext
from rest_framework import serializers

from .models import Conversation, Message


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ("id", "role", "contenu", "jetons", "created_at")


class ConversationSerializer(serializers.ModelSerializer):
    """Conversation avec ses messages ; `epreuve` est posée en écriture par son slug."""

    messages = MessageSerializer(many=True, read_only=True)
    epreuve = serializers.SlugRelatedField(
        slug_field="slug",
        queryset=ExamContext.objects.all(),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Conversation
        fields = ("id", "titre", "epreuve", "created_at", "updated_at", "messages")
        read_only_fields = ("created_at", "updated_at")
