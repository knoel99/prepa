from __future__ import annotations

from django.contrib import admin

from .models import ExamContext, GeneratedCopy, ValidationCorrige


class CopieInline(admin.TabularInline):
    model = GeneratedCopy
    extra = 0
    fields = ("provider", "nature", "model", "avec_rapport_jury", "published", "cout_usd")
    readonly_fields = ("model", "cout_usd")
    show_change_link = True


@admin.register(ExamContext)
class ExamContextAdmin(admin.ModelAdmin):
    list_display = ("concours", "filiere", "matiere", "annee", "has_sujet", "has_rapport", "slug")
    list_filter = ("filiere", "matiere", "concours", "annee")
    search_fields = ("slug", "concours", "matiere")
    inlines = [CopieInline]


@admin.register(GeneratedCopy)
class GeneratedCopyAdmin(admin.ModelAdmin):
    list_display = ("epreuve", "type", "provider", "model", "published", "cout_usd", "created_at")
    list_filter = ("nature", "avec_rapport_jury", "published", "provider")
    search_fields = ("epreuve__slug",)
    readonly_fields = ("meta", "created_at", "updated_at")

    @admin.display(description="type")
    def type(self, obj: GeneratedCopy) -> str:
        return obj.type


@admin.register(ValidationCorrige)
class ValidationCorrigeAdmin(admin.ModelAdmin):
    list_display = ("copie", "validateur", "validee_le", "annulee_le", "annulee_par")
    list_filter = ("annulee_le",)
    search_fields = ("copie__epreuve__slug", "validateur__email")
    readonly_fields = ("validee_le",)
