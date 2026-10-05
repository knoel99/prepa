"""Sérialisation des discussions. Le public ne voit ni `signale` ni `soft_deleted`."""

from __future__ import annotations

from rest_framework import serializers

from .models import (
    ANCRE_MAX,
    CONTENU_MAX,
    CORPS_MAX,
    DEMANDE_MAX,
    TITRE_MAX,
    BlocsInvalides,
    DiscussionMessage,
    DiscussionThread,
    MessageRedactionIa,
    ModificationHumaine,
    RedactionIa,
    ancre_question_valide,
    blocs_liste,
    normaliser_blocs,
)

TITRE_MIN = 3


def _texte(valeur: str, *, nom: str, minimum: int, maximum: int) -> str:
    propre = (valeur or "").strip()
    if len(propre) < minimum:
        raise serializers.ValidationError(f"{nom} trop court.")
    if len(propre) > maximum:
        raise serializers.ValidationError(f"{nom} trop long ({maximum} caractères au plus).")
    return propre


class BlocsField(serializers.Field):
    """Ids `data-bloc` : liste à la lecture, liste ou chaîne à l'écriture."""

    def to_internal_value(self, data):
        if data is None or data == "" or data == []:
            return ""
        try:
            return normaliser_blocs(data)
        except BlocsInvalides as exc:
            raise serializers.ValidationError(str(exc)) from exc

    def to_representation(self, value):
        if isinstance(value, list):
            return value
        return blocs_liste(value or "")


class ThreadSerializer(serializers.ModelSerializer):
    """Lecture publique d'un fil. `nb_messages` ne compte que les messages visibles."""

    auteur_id = serializers.IntegerField(read_only=True, allow_null=True)
    nb_messages = serializers.IntegerField(read_only=True)
    blocs = BlocsField(read_only=True)

    class Meta:
        model = DiscussionThread
        fields = [
            "id",
            "epreuve_slug",
            "titre",
            "ancre_question",
            "blocs",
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
    blocs = BlocsField(required=False, default="")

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


class ModificationSerializer(serializers.ModelSerializer):
    """Lecture de la modification qui vient d'être soumise. Pas de fil."""

    auteur_id = serializers.IntegerField(read_only=True, allow_null=True)
    blocs = BlocsField(read_only=True)

    class Meta:
        model = ModificationHumaine
        fields = ["id", "epreuve_slug", "blocs", "contenu", "auteur_id", "cree_a"]
        read_only_fields = fields


class ModificationCreationSerializer(serializers.Serializer):
    """Contenu rédigé par la personne sur les blocs choisis. Au moins un bloc."""

    blocs = BlocsField()
    contenu = serializers.CharField(trim_whitespace=False, max_length=CONTENU_MAX + 100)

    def validate_blocs(self, valeur: str) -> str:
        if not valeur:
            raise serializers.ValidationError("Sélectionnez au moins un bloc.")
        return valeur

    def validate_contenu(self, valeur: str) -> str:
        return _contenu(valeur)


def _contenu(valeur: str) -> str:
    propre = (valeur or "").strip()
    if not propre:
        raise serializers.ValidationError("Le contenu est vide.")
    if len(propre) > CONTENU_MAX:
        raise serializers.ValidationError(f"Contenu trop long ({CONTENU_MAX} caractères au plus).")
    return propre


def _demande(valeur: str) -> str:
    propre = (valeur or "").strip()
    if not propre:
        raise serializers.ValidationError("La demande est vide.")
    if len(propre) > DEMANDE_MAX:
        raise serializers.ValidationError(
            f"Demande trop longue ({DEMANDE_MAX} caractères au plus)."
        )
    return propre


def _origine(valeur: str) -> str:
    propre = (valeur or "").strip()
    if len(propre) > CONTENU_MAX:
        raise serializers.ValidationError(f"Contexte trop long ({CONTENU_MAX} caractères au plus).")
    return propre


def _blocs_non_vides(valeur: str) -> str:
    if not valeur:
        raise serializers.ValidationError("Sélectionnez au moins un bloc.")
    return valeur


class MessageRedactionSerializer(serializers.ModelSerializer):
    """Un message du chat. `role` vaut `personne` ou `ia`. Pas de badge."""

    class Meta:
        model = MessageRedactionIa
        fields = ["id", "role", "corps", "cree_a"]
        read_only_fields = fields


class RedactionIaSerializer(serializers.ModelSerializer):
    """Le chat qui vient d'être écrit. `redacteur` n'est pas dans la réponse."""

    auteur_id = serializers.IntegerField(read_only=True, allow_null=True)
    blocs = BlocsField(read_only=True)
    messages = MessageRedactionSerializer(many=True, read_only=True)

    class Meta:
        model = RedactionIa
        fields = [
            "id",
            "epreuve_slug",
            "blocs",
            "messages",
            "contenu",
            "auteur_id",
            "cree_a",
        ]
        read_only_fields = fields


class _DemandeSerializer(serializers.Serializer):
    demande = serializers.CharField(trim_whitespace=False, max_length=DEMANDE_MAX + 100)
    origine = serializers.CharField(
        required=False, allow_blank=True, trim_whitespace=False, max_length=CONTENU_MAX + 100
    )

    def validate_demande(self, valeur: str) -> str:
        return _demande(valeur)

    def validate_origine(self, valeur: str) -> str:
        return _origine(valeur)


class DemandeRedactionSerializer(_DemandeSerializer):
    """Ouverture du chat : les blocs choisis et la première demande écrite."""

    blocs = BlocsField()

    def validate_blocs(self, valeur: str) -> str:
        return _blocs_non_vides(valeur)


class MessageRedactionCreationSerializer(_DemandeSerializer):
    """Suite du chat. Les blocs restent ceux de l'ouverture."""


class ContenuRedactionSerializer(serializers.Serializer):
    """Texte du bloc soumis par la personne (le sien, ou celui proposé)."""

    contenu = serializers.CharField(trim_whitespace=False, max_length=CONTENU_MAX + 100)

    def validate_contenu(self, valeur: str) -> str:
        return _contenu(valeur)


class ContenuRedactionCreationSerializer(ContenuRedactionSerializer):
    """La personne rédige dans le bloc, sans demander au chat."""

    blocs = BlocsField()

    def validate_blocs(self, valeur: str) -> str:
        return _blocs_non_vides(valeur)
