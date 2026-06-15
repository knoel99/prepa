"""Sérialiseurs d'inscription et de profil.

À l'inscription, on crée d'un bloc le `User`, son `Profile` (filière + horodatage du
consentement RGPD) et sa dotation de facturation (offre gratuite + portefeuille de jetons),
le tout dans une transaction : pas de compte sans plan.
"""

from __future__ import annotations

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils import timezone
from rest_framework import serializers

from billing import services

from .models import Profile


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(write_only=True, validators=[validate_password])
    filiere = serializers.ChoiceField(choices=Profile.FILIERES, required=False, allow_blank=True)

    def validate_username(self, value: str) -> str:
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Ce nom d'utilisateur est déjà pris.")
        return value

    @transaction.atomic
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
        )
        Profile.objects.create(
            user=user,
            filiere=validated_data.get("filiere", ""),
            rgpd_consent_at=timezone.now(),
        )
        services.provisionner(user)   # offre gratuite + portefeuille de jetons
        return user


class MeSerializer(serializers.ModelSerializer):
    """Identité de l'élève connecté + sa filière (depuis le profil)."""

    filiere = serializers.CharField(source="profile.filiere", read_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "email", "filiere")
