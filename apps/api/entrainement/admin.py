from __future__ import annotations

from django.contrib import admin

from .models import SujetInedit


@admin.register(SujetInedit)
class SujetIneditAdmin(admin.ModelAdmin):
    list_display = ("slug", "matiere", "annee", "mode", "auteur", "cree_le")
    search_fields = ("slug", "theme", "matiere", "concours")
    readonly_fields = (
        "slug",
        "contenu",
        "copie",
        "notice",
        "cle_sujet",
        "meta",
        "cree_le",
    )
