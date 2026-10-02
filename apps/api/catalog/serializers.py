from __future__ import annotations

from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers

from .corpus_v1 import urls_officielles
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


class ExamContextListSerializer(serializers.ModelSerializer):
    """Ligne du catalogue. Lit les annotations posées par les vues (`views._annoter`) —
    aucune requête par ligne (pas de N+1)."""

    nb_copies = serializers.IntegerField(source="nb_copies_annote", read_only=True)
    has_corrige = serializers.BooleanField(source="has_corrige_annote", read_only=True)
    # Toujours faux : le Markdown sujet/rapport n'est pas réhébergé (annotation Value).
    has_sujet_markdown = serializers.BooleanField(read_only=True)
    has_rapport_markdown = serializers.BooleanField(read_only=True)
    sujet_url = serializers.SerializerMethodField()
    rapport_url = serializers.SerializerMethodField()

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
            "has_sujet_markdown",
            "has_rapport_markdown",
            "sujet_url",
            "rapport_url",
            "nb_copies",
        )

    def _url(self, obj: ExamContext, champ: str) -> str | None:
        """URL stockée en base, sinon repli manifeste (lignes antérieures à l'ingestion)."""
        stockee = getattr(obj, champ, "") or ""
        if stockee:
            return stockee
        sujet, rapport = urls_officielles(obj.concours, obj.filiere, obj.matiere, obj.annee)
        valeur = sujet if champ == "sujet_url" else rapport
        return valeur or None

    def get_sujet_url(self, obj: ExamContext) -> str | None:
        return self._url(obj, "sujet_url")

    def get_rapport_url(self, obj: ExamContext) -> str | None:
        return self._url(obj, "rapport_url")


class ExamContextDetailSerializer(ExamContextListSerializer):
    """Détail d'une épreuve avec ses copies publiées (contenu inclus, gratuit)."""

    copies = serializers.SerializerMethodField()

    class Meta(ExamContextListSerializer.Meta):
        fields = ExamContextListSerializer.Meta.fields + ("copies",)

    @extend_schema_field(CopieDetailSerializer(many=True))
    def get_copies(self, obj: ExamContext):
        # `copies_publiees` est préchargé par la vue (Prefetch → to_attr) ; repli requête
        # directe si le serializer est utilisé hors de cette vue (tests, admin).
        qs = getattr(obj, "copies_publiees", None)
        if qs is None:
            qs = obj.copies.filter(published=True)
        return CopieDetailSerializer(qs, many=True).data
