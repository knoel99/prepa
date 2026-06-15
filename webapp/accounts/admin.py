from __future__ import annotations

from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "filiere", "rgpd_consent_at", "created_at")
    list_filter = ("filiere",)
    search_fields = ("user__username", "user__email")
