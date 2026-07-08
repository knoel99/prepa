from __future__ import annotations

from rest_framework import serializers

from .models import ExamContext, GeneratedCopy


class CopieDetailSerializer(serializers.ModelSerializer):
    """Copie complète (contenu Markdown + audit) — pour la page d'une épreuve."""

    type = serializers.CharField(read_only=True)

    class Meta:
        model = GeneratedCopy
        fields = (
            "id",
            "type",
            "avec_rapport_jury",
            "provider",
            "model",
            "published",
            "cout_usd",
            "contenu",
            "analyse",
            "meta",
        )


def _a_un_corrige(obj: ExamContext) -> bool:
    """Vrai ssi une copie publiée a été générée avec le rapport du jury (un corrigé).

    C'est le signal « corrigé vérifié » : rapport disponible ET corrigé réellement
    produit avec ce rapport en support.
    """
    # ponytail: .exists() par ligne (N+1) ; annoter par Exists() si le catalogue grossit.
    return obj.copies.filter(published=True, avec_rapport_jury=True).exists()


class ExamContextListSerializer(serializers.ModelSerializer):
    nb_copies = serializers.IntegerField(source="copies.count", read_only=True)
    has_corrige = serializers.SerializerMethodField()

    class Meta:
        model = ExamContext
        fields = (
            "slug",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "has_sujet",
            "has_rapport",
            "has_corrige",
            "nb_copies",
        )

    def get_has_corrige(self, obj: ExamContext) -> bool:
        return _a_un_corrige(obj)


class ExamContextDetailSerializer(serializers.ModelSerializer):
    """Détail d'une épreuve avec ses copies publiées (contenu inclus, gratuit)."""

    copies = serializers.SerializerMethodField()
    has_corrige = serializers.SerializerMethodField()

    class Meta:
        model = ExamContext
        fields = (
            "slug",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "has_sujet",
            "has_rapport",
            "has_corrige",
            "copies",
        )

    def get_has_corrige(self, obj: ExamContext) -> bool:
        return _a_un_corrige(obj)

    def get_copies(self, obj: ExamContext):
        qs = obj.copies.filter(published=True)
        return CopieDetailSerializer(qs, many=True).data
