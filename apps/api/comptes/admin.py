from django.contrib import admin

from .models import (
    Abonnement,
    IdentiteExterne,
    JetonReinitialisation,
    JetonVerificationEmail,
    VerificationEmail,
)


@admin.register(Abonnement)
class AbonnementAdmin(admin.ModelAdmin):
    list_display = ("user", "forfait", "statut", "mis_a_jour_le")
    search_fields = ("user__email", "stripe_customer_id")
    readonly_fields = ("mis_a_jour_le", "stripe_customer_id", "stripe_subscription_id")


@admin.register(IdentiteExterne)
class IdentiteExterneAdmin(admin.ModelAdmin):
    list_display = ("user", "fournisseur", "sujet", "cree_le")
    search_fields = ("sujet", "user__email")
    readonly_fields = ("cree_le",)


@admin.register(VerificationEmail)
class VerificationEmailAdmin(admin.ModelAdmin):
    list_display = ("user", "email", "confirmee_le")
    search_fields = ("email",)
    readonly_fields = ("confirmee_le",)


@admin.register(JetonVerificationEmail)
class JetonVerificationEmailAdmin(admin.ModelAdmin):
    list_display = ("user", "email", "cree_le", "expire_le", "utilise_le")
    search_fields = ("email",)
    readonly_fields = ("empreinte", "cree_le", "expire_le", "utilise_le")


@admin.register(JetonReinitialisation)
class JetonReinitialisationAdmin(admin.ModelAdmin):
    list_display = ("user", "email", "cree_le", "expire_le", "utilise_le")
    search_fields = ("email",)
    readonly_fields = ("empreinte", "cree_le", "expire_le", "utilise_le")
