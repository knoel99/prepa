from __future__ import annotations

from rest_framework import serializers

from .models import CopieIA, Epreuve


class CopieSummarySerializer(serializers.ModelSerializer):
    """Copie sans le contenu lourd — pour les listes."""

    type = serializers.CharField(read_only=True)

    class Meta:
        model = CopieIA
        fields = ("id", "type", "provider", "model", "published", "cout_usd")


class CopieDetailSerializer(serializers.ModelSerializer):
    """Copie complète (contenu Markdown + audit) — pour la page d'une épreuve."""

    type = serializers.CharField(read_only=True)

    class Meta:
        model = CopieIA
        fields = ("id", "type", "avec_rapport_jury", "provider", "model", "published",
                  "cout_usd", "contenu", "analyse", "meta")


class EpreuveListSerializer(serializers.ModelSerializer):
    nb_copies = serializers.IntegerField(source="copies.count", read_only=True)

    class Meta:
        model = Epreuve
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "nb_copies")


class EpreuveDetailSerializer(serializers.ModelSerializer):
    """Détail d'une épreuve avec ses copies publiées (contenu inclus, gratuit)."""

    copies = serializers.SerializerMethodField()

    class Meta:
        model = Epreuve
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "copies")

    def get_copies(self, obj: Epreuve):
        qs = obj.copies.filter(published=True)
        return CopieDetailSerializer(qs, many=True).data
