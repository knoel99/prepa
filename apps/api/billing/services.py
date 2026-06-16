"""Logique métier des jetons et des abonnements (sans I/O Stripe — cf. stripe_service).

Toutes les mutations de solde passent par `_ecrire_solde`, qui pose un `Mouvement` dans
le même `transaction.atomic` + `select_for_update` que la mise à jour du `Portefeuille` :
le solde et son journal ne peuvent pas diverger, même sous appels concurrents.

Doctrine des jetons mensuels : l'allocation d'un palier n'est **pas cumulable** — à chaque
nouvelle période (inscription, changement d'offre, renouvellement Stripe) le solde est
*réinitialisé* à l'allocation de l'offre, pas additionné.
"""

from __future__ import annotations

from django.contrib.auth.models import User
from django.db import transaction
from django.utils import timezone

from .models import Abonnement, Mouvement, Offre, Portefeuille


class JetonsInsuffisants(Exception):
    """Levée quand le solde ne couvre pas le coût d'une action métrée."""

    def __init__(self, solde: int, requis: int) -> None:
        self.solde = solde
        self.requis = requis
        super().__init__(f"Solde insuffisant : {solde} jeton(s) pour {requis} requis.")


def _ecrire_solde(portefeuille: Portefeuille, nouveau_solde: int, motif: str) -> Portefeuille:
    """Fixe le solde, journalise le mouvement (delta déduit), recharge l'horodatage."""
    delta = nouveau_solde - portefeuille.solde
    portefeuille.solde = nouveau_solde
    if delta > 0:
        portefeuille.recharge_le = timezone.now()
    portefeuille.save(update_fields=["solde", "recharge_le", "updated_at"])
    Mouvement.objects.create(
        portefeuille=portefeuille, delta=delta, motif=motif, solde_apres=nouveau_solde
    )
    return portefeuille


@transaction.atomic
def provisionner(user: User) -> Abonnement:
    """Dote un nouvel élève : abonnement sur l'offre gratuite + portefeuille rechargé.

    Idempotent : réexécuté sur un compte déjà doté, il ne recrée rien et ne recharge pas.
    """
    portefeuille, cree_pf = Portefeuille.objects.select_for_update().get_or_create(user=user)
    offre = Offre.objects.filter(code=Offre.GRATUIT).first()
    abonnement, cree_ab = Abonnement.objects.get_or_create(
        user=user,
        defaults={"offre": offre} if offre else {},
    )
    if cree_pf and offre:
        _ecrire_solde(portefeuille, offre.jetons_mensuels, motif="inscription_gratuit")
    return abonnement


@transaction.atomic
def consommer(user: User, cout: int, motif: str) -> int:
    """Débite `cout` jetons pour une action métrée. Renvoie le nouveau solde.

    Lève `JetonsInsuffisants` (sans rien débiter) si le solde ne couvre pas le coût.
    """
    portefeuille = Portefeuille.objects.select_for_update().get(user=user)
    if portefeuille.solde < cout:
        raise JetonsInsuffisants(portefeuille.solde, cout)
    _ecrire_solde(portefeuille, portefeuille.solde - cout, motif=motif)
    return portefeuille.solde


@transaction.atomic
def crediter(user: User, montant: int, motif: str) -> int:
    """Ajoute `montant` jetons (cadeau, geste commercial). Renvoie le nouveau solde."""
    portefeuille = Portefeuille.objects.select_for_update().get(user=user)
    _ecrire_solde(portefeuille, portefeuille.solde + montant, motif=motif)
    return portefeuille.solde


@transaction.atomic
def appliquer_offre(
    user: User,
    offre: Offre,
    *,
    statut: str = Abonnement.ACTIF,
    stripe_customer_id: str | None = None,
    stripe_subscription_id: str | None = None,
    periode_fin=None,
    recharger: bool = True,
) -> Abonnement:
    """Bascule l'élève sur `offre` et (par défaut) réinitialise son solde à l'allocation.

    Point d'entrée des transitions de palier, qu'elles viennent du webhook Stripe (paiement
    confirmé, renouvellement) ou d'un changement administratif. `recharger=False` sert aux
    transitions qui ne remettent pas de jetons (ex. passage en `impaye`).
    """
    abonnement, _ = Abonnement.objects.select_for_update().get_or_create(
        user=user, defaults={"offre": offre}
    )
    abonnement.offre = offre
    abonnement.statut = statut
    if stripe_customer_id is not None:
        abonnement.stripe_customer_id = stripe_customer_id
    if stripe_subscription_id is not None:
        abonnement.stripe_subscription_id = stripe_subscription_id
    if periode_fin is not None:
        abonnement.periode_fin = periode_fin
    abonnement.save()

    if recharger:
        portefeuille, _ = Portefeuille.objects.select_for_update().get_or_create(user=user)
        _ecrire_solde(portefeuille, offre.jetons_mensuels, motif=f"recharge_{offre.code}")
    return abonnement
