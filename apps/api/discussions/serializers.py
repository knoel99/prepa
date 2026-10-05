"""Sérialisation des discussions. Le public ne voit ni `signale` ni `soft_deleted`."""

from __future__ import annotations

from rest_framework import serializers

from .models import (
    ANCRE_MAX,
    CORPS_MAX,
    TITRE_MAX,
    DiscussionMessage,
    DiscussionThread,
    ancre_question_valide,
)

TITRE_MIN = 3


def _texte(valeur: str, *, nom: str, minimum: int, maximum: int) -> str:
    propre = (valeur or "").strip()
    if len(propre) < minimum:
        raise serializers.ValidationError(f"{nom} trop court.")
    if len(propre) > maximum:
        raise serializers.ValidationError(f"{nom} trop long ({maximum} caractères au plus).")
    return propre


class ThreadSerializer(serializers.ModelSerializer):
    """Lecture publique d'un fil. `nb_messages` ne compte que les messages visibles."""

    auteur_id = serializers.IntegerField(read_only=True, allow_null=True)
    nb_messages = serializers.IntegerField(read_only=True)

    class Meta:
        model = DiscussionThread
        fields = [
            "id",
            "epreuve_slug",
            "titre",
            "ancre_question",
            "auteur_id",
            "cree_a",
            "dernier_message_a",
            "nb_messages",
        ]
        read_only_fields = fields


class ThreadCreationSerializer(serializers.Serializer):
    """Un fil naît avec son premier message : pas de fil vide."""

    titre = serializers.CharField(trim_whitespace=False, max_length=TITRE_MAX + 100)
    corps = serializers.CharField(trim_whitespace=False, max_length=CORPS_MAX + 100)
    ancre_question = serializers.CharField(
        required=False, allow_blank=True, trim_whitespace=True, max_length=ANCRE_MAX + 100
    )

    def validate_titre(self, valeur: str) -> str:
        return _texte(valeur, nom="Titre", minimum=TITRE_MIN, maximum=TITRE_MAX)

    def validate_corps(self, valeur: str) -> str:
        return _texte(valeur, nom="Message", minimum=1, maximum=CORPS_MAX)

    def validate_ancre_question(self, valeur: str) -> str:
        propre = (valeur or "").strip()
        if not propre:
            return ""
        if not ancre_question_valide(propre):
            raise serializers.ValidationError("Ancre de question invalide.")
        return propre


class MessageSerializer(serializers.ModelSerializer):
    """Lecture publique d'un message."""

    auteur_id = serializers.IntegerField(read_only=True, allow_null=True)
    thread_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = DiscussionMessage
        fields = ["id", "thread_id", "auteur_id", "corps", "cree_a"]
        read_only_fields = fields


class MessageCreationSerializer(serializers.Serializer):
    corps = serializers.CharField(trim_whitespace=False, max_length=CORPS_MAX + 100)

    def validate_corps(self, valeur: str) -> str:
        return _texte(valeur, nom="Message", minimum=1, maximum=CORPS_MAX)


class MessageStaffSerializer(MessageSerializer):
    """Vue de modération : les deux drapeaux, et l'épreuve du fil."""

    epreuve_slug = serializers.CharField(source="thread.epreuve_slug", read_only=True)

    class Meta(MessageSerializer.Meta):
        fields = [*MessageSerializer.Meta.fields, "epreuve_slug", "soft_deleted", "signale"]
        read_only_fields = fields


class SignalementSerializer(serializers.Serializer):
    signale = serializers.BooleanField()
