from __future__ import annotations

from django.contrib import admin

from .models import Conversation, Message


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    fields = ("role", "contenu", "jetons", "created_at")
    readonly_fields = ("created_at",)


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("__str__", "user", "epreuve", "updated_at")
    search_fields = ("titre", "user__username")
    raw_id_fields = ("user", "epreuve")
    inlines = [MessageInline]
