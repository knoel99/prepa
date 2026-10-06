"""Sérialisation des sujets inédits. Le client ne fournit pas le Markdown."""

from __future__ import annotations

from rest_framework import serializers

from .models import THEME_MAX, SujetInedit

_EPREUVES = (("A", "Maths A"), ("B", "Maths B"))
_ANNEE_MIN = 2010
_ANNEE_MAX = 2030


class DemandeSujetSerializer(serializers.Serializer):
    epreuve = serializers.ChoiceField(choices=_EPREUVES)
    annee = serializers.IntegerField(min_value=_ANNEE_MIN, max_value=_ANNEE_MAX)
    theme = serializers.CharField(
        max_length=THEME_MAX, allow_blank=True, required=False, default=""
    )

    def validate_theme(self, valeur: str) -> str:
        propre = " ".join(valeur.split())
        if any(ord(caractere) < 32 for caractere in propre):
            raise serializers.ValidationError("Le thème contient un caractère refusé.")
        return propre


class SujetResumeSerializer(serializers.ModelSerializer):
    etiquette = serializers.CharField(read_only=True)

    class Meta:
        model = SujetInedit
        fields = (
            "slug",
            "epreuve",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "theme",
            "mode",
            "etiquette",
            "cree_le",
        )


class SujetDetailSerializer(SujetResumeSerializer):
    class Meta(SujetResumeSerializer.Meta):
        fields = (
            *SujetResumeSerializer.Meta.fields,
            "contenu",
            "copie",
            "notice",
            "cle_sujet",
        )
