from __future__ import annotations

from django.contrib import admin

from .models import Depot


@admin.register(Depot)
class DepotAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "auteur",
        "epreuve_slug",
        "voie",
        "statut",
        "moteur",
        "score_qualite_20",
        "cree_le",
    )
    list_filter = ("statut", "voie", "format_source", "moteur")
    search_fields = ("epreuve_slug", "auteur__email")
    readonly_fields = ("contenu", "verdict", "cree_le", "note_le")
