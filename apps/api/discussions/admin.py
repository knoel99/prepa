from __future__ import annotations

from django.contrib import admin

from .models import DiscussionMessage, DiscussionThread, ModificationHumaine


class MessageInline(admin.TabularInline):
    model = DiscussionMessage
    extra = 0
    fields = ("auteur", "corps", "cree_a", "soft_deleted", "signale")
    readonly_fields = ("auteur", "corps", "cree_a")
    show_change_link = True


@admin.register(DiscussionThread)
class DiscussionThreadAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "epreuve_slug",
        "ancre_question",
        "auteur",
        "dernier_message_a",
        "soft_deleted",
    )
    list_filter = ("soft_deleted",)
    search_fields = ("epreuve_slug", "titre", "ancre_question", "blocs")
    readonly_fields = ("auteur", "cree_a")
    inlines = [MessageInline]


@admin.register(ModificationHumaine)
class ModificationHumaineAdmin(admin.ModelAdmin):
    list_display = ("id", "epreuve_slug", "blocs", "auteur", "cree_a")
    search_fields = ("epreuve_slug", "blocs", "contenu")
    readonly_fields = ("epreuve_slug", "blocs", "contenu", "auteur", "cree_a")


@admin.register(DiscussionMessage)
class DiscussionMessageAdmin(admin.ModelAdmin):
    list_display = ("id", "thread", "auteur", "cree_a", "soft_deleted", "signale")
    list_filter = ("signale", "soft_deleted")
    search_fields = ("thread__epreuve_slug", "corps")
    readonly_fields = ("thread", "auteur", "corps", "cree_a")
