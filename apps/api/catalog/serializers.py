from __future__ import annotations

from rest_framework import serializers

from .models import GeneratedCopy, ExamContext


class CopieDetailSerializer(serializers.ModelSerializer):
    """Copie complète (contenu Markdown + audit) — pour la page d'une épreuve."""

    type = serializers.CharField(read_only=True)

    class Meta:
        model = GeneratedCopy
        fields = ("id", "type", "avec_rapport_jury", "provider", "model", "published",
                  "cout_usd", "contenu", "analyse", "meta")


class ExamContextListSerializer(serializers.ModelSerializer):
    nb_copies = serializers.IntegerField(source="copies.count", read_only=True)
    has_corrige = serializers.SerializerMethodField()

    class Meta:
        model = ExamContext
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "nb_copies", "has_corrige")

    def get_has_corrige(self, obj: ExamContext) -> bool:
        """True si un corrigé (rapport de jury injecté) est publié pour l'épreuve.

        Alimente le badge de confiance du catalogue ; ne compte que les copies
        publiées, c.-à-d. réellement ouvrables par le client.
        """
        return obj.copies.filter(published=True, avec_rapport_jury=True).exists()


class ExamContextDetailSerializer(serializers.ModelSerializer):
    """Détail d'une épreuve avec ses copies publiées (contenu inclus, gratuit)."""

    copies = serializers.SerializerMethodField()

    class Meta:
        model = ExamContext
        fields = ("slug", "concours", "filiere", "matiere", "annee",
                  "has_sujet", "has_rapport", "copies")

    def get_copies(self, obj: ExamContext):
        qs = obj.copies.filter(published=True)
        return CopieDetailSerializer(qs, many=True).data
