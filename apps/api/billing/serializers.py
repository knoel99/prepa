from __future__ import annotations

from rest_framework import serializers

from .models import Offre


class OffreSerializer(serializers.ModelSerializer):
    """Palier d'abonnement, exposé publiquement (page tarifs)."""

    est_gratuite = serializers.BooleanField(read_only=True)

    class Meta:
        model = Offre
        fields = ("code", "libelle", "prix_eur", "jetons_mensuels", "est_gratuite")


class MonPlanSerializer(serializers.Serializer):
    """Vue agrégée du plan d'un élève : son offre, son statut et son solde de jetons."""

    offre = OffreSerializer()
    statut = serializers.CharField()
    periode_fin = serializers.DateTimeField(allow_null=True)
    jetons = serializers.IntegerField()
