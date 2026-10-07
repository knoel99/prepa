"""Inscription par e-mail et jeton SimpleJWT sans e-mail dans les claims."""

from __future__ import annotations

from django.contrib.auth import get_user_model
from django.contrib.auth.models import update_last_login
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as ErreurValidation
from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.settings import api_settings

from .role import role_de

User = get_user_model()


class InscriptionSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate_email(self, valeur: str) -> str:
        email = valeur.strip().lower()
        if len(email) > 150:
            raise serializers.ValidationError("L'adresse dépasse 150 caractères, limite du compte.")
        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError("Un compte existe déjà avec cette adresse.")
        return email

    def validate(self, attrs):
        email = attrs["email"]
        try:
            validate_password(attrs["password"], user=User(username=email, email=email))
        except ErreurValidation as exc:
            raise serializers.ValidationError({"password": list(exc.messages)}) from exc
        return attrs

    def create(self, validated_data):
        email = validated_data["email"]
        # username = e-mail : le modèle User par défaut exige un identifiant, pas un second secret.
        return User.objects.create_user(
            username=email,
            email=email,
            password=validated_data["password"],
        )


class JetonSerializer(TokenObtainPairSerializer):
    """Login e-mail + mot de passe. Le claim `role` remplace l'e-mail dans le jeton."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop(User.USERNAME_FIELD, None)
        self.fields["email"] = serializers.EmailField(write_only=True)
        self.fields["password"] = serializers.CharField(write_only=True, trim_whitespace=False)

    @classmethod
    def get_token(cls, user):
        jeton = super().get_token(user)
        jeton["role"] = role_de(user)
        return jeton

    def validate(self, attrs):
        email = attrs["email"].strip().lower()
        user = User.objects.filter(email__iexact=email).first()
        mot_de_passe = attrs["password"]
        if user is None or not user.is_active or not user.check_password(mot_de_passe):
            raise AuthenticationFailed("Identifiants invalides.", code="identifiants_invalides")
        self.user = user
        if api_settings.UPDATE_LAST_LOGIN:
            update_last_login(None, user)
        rafraichissement = self.get_token(user)
        return {
            "access": str(rafraichissement.access_token),
            "refresh": str(rafraichissement),
        }


class DemandeReinitialisationSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def validate_email(self, valeur: str) -> str:
        return valeur.strip().lower()


class ReinitialisationSerializer(serializers.Serializer):
    jeton = serializers.CharField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    confirmation = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        if attrs["password"] != attrs["confirmation"]:
            raise serializers.ValidationError(
                {"confirmation": ["Les deux mots de passe diffèrent."]}
            )
        return attrs


class ChangementMotDePasseSerializer(serializers.Serializer):
    """`password` est l'actuel, comme à la suppression. `nouveau` est le suivant."""

    nouveau = serializers.CharField(write_only=True, trim_whitespace=False)
    confirmation = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        if attrs["nouveau"] != attrs["confirmation"]:
            raise serializers.ValidationError(
                {"confirmation": ["Les deux mots de passe diffèrent."]}
            )
        user = self.context["request"].user
        try:
            validate_password(attrs["nouveau"], user=user)
        except ErreurValidation as exc:
            raise serializers.ValidationError({"nouveau": list(exc.messages)}) from exc
        if user.check_password(attrs["nouveau"]):
            raise serializers.ValidationError(
                {"nouveau": ["Le nouveau mot de passe doit différer de l'actuel."]}
            )
        return attrs
