from __future__ import annotations

from django.contrib import admin

from .models import Corrige, Epreuve


class CorrigeInline(admin.TabularInline):
    model = Corrige
    extra = 0
    fields = ("provider", "model", "published", "cout_usd")
    readonly_fields = ("model", "cout_usd")
    show_change_link = True


@admin.register(Epreuve)
class EpreuveAdmin(admin.ModelAdmin):
    list_display = ("concours", "filiere", "matiere", "annee", "has_sujet",
                    "has_rapport", "slug")
    list_filter = ("filiere", "matiere", "concours", "annee")
    search_fields = ("slug", "concours", "matiere")
    inlines = [CorrigeInline]


@admin.register(Corrige)
class CorrigeAdmin(admin.ModelAdmin):
    list_display = ("epreuve", "provider", "model", "published", "cout_usd", "created_at")
    list_filter = ("published", "provider")
    search_fields = ("epreuve__slug",)
    readonly_fields = ("meta", "created_at", "updated_at")
