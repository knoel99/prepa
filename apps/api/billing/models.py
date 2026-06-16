"""Facturation du plan payant : offres à paliers (Stripe) et jetons (monnaie d'usage).

Architecture à paliers : chaque **Offre** (Gratuit / Pro / Premium) ouvre droit à un
nombre de **jetons** mensuels. Le **Portefeuille** porte le solde de jetons de l'élève ;
chaque action métrée (un message au tuteur) débite des jetons via `services.consommer`,
et chaque renouvellement Stripe (ou l'inscription, pour l'offre gratuite) les recharge.

Séparation des responsabilités :
- `Offre`        : catalogue des paliers (donnée de référence, semée par migration) ;
- `Abonnement`   : le palier courant d'un élève + son miroir Stripe (customer/subscription) ;
- `Portefeuille` : le solde de jetons ;
- `Mouvement`    : le journal append-only des débits/crédits (audit du métrage).
"""

from __future__ import annotations

from django.conf import settings
from django.db import models


class Offre(models.Model):
    """Un palier d'abonnement. `stripe_price_id` est vide pour l'offre gratuite."""

    GRATUIT = "gratuit"

    code = models.SlugField(max_length=32, unique=True)        # "gratuit", "pro", "premium"
    libelle = models.CharField(max_length=64)                  # "Pro"
    prix_eur = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    jetons_mensuels = models.PositiveIntegerField(default=0)
    stripe_price_id = models.CharField(max_length=64, blank=True)
    actif = models.BooleanField(default=True)
    ordre = models.PositiveSmallIntegerField(default=0)        # tri d'affichage

    class Meta:
        ordering = ["ordre", "prix_eur"]
        verbose_name = "offre"

    @property
    def est_gratuite(self) -> bool:
        return self.code == self.GRATUIT or self.prix_eur == 0

    def __str__(self) -> str:
        return f"{self.libelle} ({self.jetons_mensuels} jetons/mois)"


class Abonnement(models.Model):
    """Le palier courant d'un élève et son état Stripe.

    Tout élève a un Abonnement (créé à l'inscription sur l'offre gratuite). Le passage à
    un palier payant est confirmé par le webhook Stripe (`checkout.session.completed` puis
    `customer.subscription.*`), qui met `statut` à jour et recharge le portefeuille.
    """

    ACTIF = "actif"
    EN_ATTENTE = "en_attente"   # Checkout ouvert, paiement non confirmé
    IMPAYE = "impaye"           # échec de prélèvement (past_due/unpaid)
    ANNULE = "annule"
    STATUTS = [
        (ACTIF, "Actif"), (EN_ATTENTE, "En attente"),
        (IMPAYE, "Impayé"), (ANNULE, "Annulé"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="abonnement"
    )
    offre = models.ForeignKey(Offre, on_delete=models.PROTECT, related_name="abonnements")
    statut = models.CharField(max_length=16, choices=STATUTS, default=ACTIF)
    stripe_customer_id = models.CharField(max_length=64, blank=True)
    stripe_subscription_id = models.CharField(max_length=64, blank=True)
    periode_fin = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.user} — {self.offre.libelle} ({self.get_statut_display()})"


class Portefeuille(models.Model):
    """Le solde de jetons d'un élève (monnaie d'usage du plan payant)."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="portefeuille"
    )
    solde = models.PositiveIntegerField(default=0)
    recharge_le = models.DateTimeField(null=True, blank=True)   # dernière recharge
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.user} — {self.solde} jetons"


class Mouvement(models.Model):
    """Une écriture du journal des jetons (débit < 0, crédit > 0). Append-only."""

    portefeuille = models.ForeignKey(
        Portefeuille, on_delete=models.CASCADE, related_name="mouvements"
    )
    delta = models.IntegerField()                # négatif = consommation, positif = recharge
    motif = models.CharField(max_length=64)      # "tuteur_message", "recharge_pro", …
    solde_apres = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        signe = "+" if self.delta >= 0 else ""
        return f"{signe}{self.delta} ({self.motif}) → {self.solde_apres}"
