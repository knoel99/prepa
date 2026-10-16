"""Identité externe, confirmation d'adresse et réinitialisation du mot de passe.

Le sujet du fournisseur, pas l'e-mail, est la clé stable d'une identité externe.
La confirmation d'adresse est un autre fait : un lien à usage unique, puis une
ligne `VerificationEmail` qui seule peut porter le rôle vérifié.
Le lien de réinitialisation est un troisième fait, distinct : il change le mot
de passe, pas le rôle.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models


class IdentiteExterne(models.Model):
    """Lien entre un compte local et un sujet déjà vérifié chez un fournisseur.

    L'e-mail n'est pas une clé : un même e-mail peut changer de propriétaire.
    Le rattachement à un compte mot de passe existant n'est pas décidé ici.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="identites_externes",
    )
    fournisseur = models.CharField(max_length=16)
    emetteur = models.CharField(max_length=200)
    identifiant_client = models.CharField(max_length=200)
    sujet = models.CharField(max_length=255)
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Préfixe auth_ : le schéma Postgres `auth` (voir comptes.postgres).
        db_table = "auth_identite_externe"
        constraints = [
            models.UniqueConstraint(
                fields=["fournisseur", "emetteur", "identifiant_client", "sujet"],
                name="auth_identite_externe_sujet_unique",
            )
        ]


class JetonVerificationEmail(models.Model):
    """Lien de confirmation : l'empreinte du secret, jamais le secret lui-même.

    La signature Django porte l'identifiant et le secret, avec une date.
    `utilise_le` rend le lien à usage unique. Un nouveau lien invalide les
    précédents encore ouverts.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jetons_verification_email",
    )
    empreinte = models.CharField(max_length=64, unique=True)
    email = models.EmailField()
    cree_le = models.DateTimeField(auto_now_add=True)
    expire_le = models.DateTimeField()
    utilise_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "auth_jeton_verification_email"


class VerificationEmail(models.Model):
    """Adresse confirmée par le clic. Une ligne par compte.

    Le rôle vérifié se déduit de cette ligne, de l'adresse actuelle du compte
    et de la liste de domaines. Il n'est pas recopié ailleurs.
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="verification_email",
    )
    email = models.EmailField()
    confirmee_le = models.DateTimeField()

    class Meta:
        db_table = "auth_verification_email"


class JetonReinitialisation(models.Model):
    """Lien « mot de passe oublié » : empreinte du secret, usage unique, expiration.

    Même forme que le lien de confirmation d'adresse. Un nouveau lien invalide
    les précédents encore ouverts. Le secret ne quitte pas la signature.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="jetons_reinitialisation",
    )
    empreinte = models.CharField(max_length=64, unique=True)
    email = models.EmailField()
    cree_le = models.DateTimeField(auto_now_add=True)
    expire_le = models.DateTimeField()
    utilise_le = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "auth_jeton_reinitialisation"


class Abonnement(models.Model):
    """Forfait du compte. Gratuit tant qu'aucun abonnement Stripe n'est ouvert.

    Le forfait est la donnée métier (`gratuit`, `pro`, `max5`, `max20`).
    Le statut dit si le paiement Stripe est en cours, en échec ou résilié.
    """

    FORFAIT_GRATUIT = "gratuit"
    FORFAITS = (
        ("gratuit", "Gratuit"),
        ("pro", "Pro"),
        ("max5", "Max x5"),
        ("max20", "Max x20"),
    )
    STATUTS = (
        ("aucun", "Aucun"),
        ("actif", "Actif"),
        ("impaye", "Impayé"),
        ("resilie", "Résilié"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="abonnement",
    )
    forfait = models.CharField(max_length=16, choices=FORFAITS, default=FORFAIT_GRATUIT)
    statut = models.CharField(max_length=16, choices=STATUTS, default="aucun")
    stripe_customer_id = models.CharField(max_length=255, blank=True, default="")
    stripe_subscription_id = models.CharField(max_length=255, blank=True, default="")
    # Vrai une fois qu'une clôture a été écrite par ce code (l'identifiant est
    # dans AbonnementClos). Les lignes plus anciennes restent fausses : elles
    # n'ont plus d'identifiant à comparer.
    clos_enregistre = models.BooleanField(default=False)
    mis_a_jour_le = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "auth_abonnement"
        constraints = [
            models.UniqueConstraint(
                fields=["stripe_customer_id"],
                condition=~models.Q(stripe_customer_id=""),
                name="auth_abonnement_customer_unique",
            ),
            models.UniqueConstraint(
                fields=["stripe_subscription_id"],
                condition=~models.Q(stripe_subscription_id=""),
                name="auth_abonnement_subscription_unique",
            ),
        ]


class AbonnementClos(models.Model):
    """Abonnement Stripe terminé. Cet identifiant ne rouvre plus un forfait.

    ``canceled`` et ``incomplete_expired`` sont définitifs : un nouvel achat
    reçoit un autre ``sub_``. On garde l'identifiant ici parce que la ligne
    ``Abonnement`` l'efface à la résiliation, pour pouvoir en porter un nouveau.
    """

    stripe_subscription_id = models.CharField(max_length=255, unique=True)
    clos_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "auth_abonnement_clos"


class EvenementStripe(models.Model):
    """Événement déjà appliqué. Stripe réessaie : le même identifiant ne réécrit rien.

    Deux identifiants distincts peuvent arriver dans le désordre. Empêcher
    la réouverture d'un abonnement clos se fait dans ``AbonnementClos``.
    """

    identifiant = models.CharField(max_length=255, unique=True)
    type = models.CharField(max_length=64, blank=True, default="")
    recu_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "auth_evenement_stripe"
