"""Réponses des dépôts. L'entrée est lue dans `reception`, pas ici.

La liste omet le texte : une copie tient jusqu'à 100 000 caractères. Le détail
le renvoie, avec le verdict.
"""

from __future__ import annotations

from rest_framework import serializers

from .models import Depot


class DepotResumeSerializer(serializers.ModelSerializer):
    score_qualite_20 = serializers.FloatField(allow_null=True)
    note_jury_20 = serializers.FloatField(allow_null=True)

    class Meta:
        model = Depot
        fields = (
            "id",
            "epreuve_slug",
            "voie",
            "statut",
            "format_source",
            "nom_fichier",
            "moteur",
            "score_qualite_20",
            "note_jury_20",
            "erreur",
            "cree_le",
            "note_le",
        )
        read_only_fields = fields


class DepotDetailSerializer(DepotResumeSerializer):
    class Meta(DepotResumeSerializer.Meta):
        fields = (
            *DepotResumeSerializer.Meta.fields,
            "contenu",
            "synthese",
            "verdict",
        )
        read_only_fields = fields
