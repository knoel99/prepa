from __future__ import annotations

from django.contrib import admin

from .models import Abonnement, Mouvement, Offre, Portefeuille


@admin.register(Offre)
class OffreAdmin(admin.ModelAdmin):
    list_display = ("libelle", "code", "prix_eur", "jetons_mensuels", "actif", "ordre")
    list_editable = ("actif", "ordre")


@admin.register(Abonnement)
class AbonnementAdmin(admin.ModelAdmin):
    list_display = ("user", "offre", "statut", "periode_fin", "updated_at")
    list_filter = ("statut", "offre")
    search_fields = ("user__username", "user__email", "stripe_customer_id")
    readonly_fields = ("created_at", "updated_at")


class MouvementInline(admin.TabularInline):
    model = Mouvement
    extra = 0
    fields = ("delta", "motif", "solde_apres", "created_at")
    readonly_fields = fields
    can_delete = False


@admin.register(Portefeuille)
class PortefeuilleAdmin(admin.ModelAdmin):
    list_display = ("user", "solde", "recharge_le", "updated_at")
    search_fields = ("user__username", "user__email")
    readonly_fields = ("created_at", "updated_at")
    inlines = [MouvementInline]


@admin.register(Mouvement)
class MouvementAdmin(admin.ModelAdmin):
    list_display = ("portefeuille", "delta", "motif", "solde_apres", "created_at")
    list_filter = ("motif",)
    search_fields = ("portefeuille__user__username",)
