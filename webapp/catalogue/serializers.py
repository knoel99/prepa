from __future__ import annotations

from rest_framework import serializers

from .models import Corrige, Epreuve


class CorrigeSummarySerializer(serializers.ModelSerializer):
    """Corrigé sans le contenu lourd — pour les listes."""

    class Meta:
        model = Corrige
        fields = ("id", "provider", "model", "published", "cout_usd")


class CorrigeDetailSerializer(serializers.ModelSerializer):
    """Corrigé complet (contenu Markdown + audit) — pour la page d'une épreuve."""

    class Meta:
        model = Corrige
        fields = ("id", "provider", "model", "published", "cout_usd",
                  "contenu", "analyse", "meta")


class EpreuveListSerializer(serializers.ModelSerializer):
    nb_corriges = serializers.IntegerField(source="corriges.count", read_only=True)

    class Meta:
        model = Epreuve
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "nb_corriges")


class EpreuveDetailSerializer(serializers.ModelSerializer):
    """Détail d'une épreuve avec ses corrigés publiés (contenu inclus, gratuit)."""

    corriges = serializers.SerializerMethodField()

    class Meta:
        model = Epreuve
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "corriges")

    def get_corriges(self, obj: Epreuve):
        qs = obj.corriges.filter(published=True)
        return CorrigeDetailSerializer(qs, many=True).data
