from __future__ import annotations

from django.contrib import admin

from .models import GeneratedCopy, ExamContext


class CopieInline(admin.TabularInline):
    model = GeneratedCopy
    extra = 0
    fields = ("provider", "model", "avec_rapport_jury", "published", "cout_usd")
    readonly_fields = ("model", "cout_usd")
    show_change_link = True


@admin.register(ExamContext)
class ExamContextAdmin(admin.ModelAdmin):
    list_display = ("concours", "filiere", "matiere", "annee", "has_sujet",
                    "has_rapport", "slug")
    list_filter = ("filiere", "matiere", "concours", "annee")
    search_fields = ("slug", "concours", "matiere")
    inlines = [CopieInline]


@admin.register(GeneratedCopy)
class GeneratedCopyAdmin(admin.ModelAdmin):
    list_display = ("epreuve", "type", "provider", "model", "published",
                    "cout_usd", "created_at")
    list_filter = ("avec_rapport_jury", "published", "provider")
    search_fields = ("epreuve__slug",)
    readonly_fields = ("meta", "created_at", "updated_at")

    @admin.display(description="type")
    def type(self, obj: GeneratedCopy) -> str:
        return obj.type
