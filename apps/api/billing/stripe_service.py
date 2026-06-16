"""Pont Stripe : ouverture d'une session Checkout et traitement des webhooks.

Frontière d'I/O réseau de la facturation. Le SDK `stripe` est importé **paresseusement**
dans chaque fonction : l'app se charge (et les tests qui ne touchent pas Stripe tournent)
même si le paquet n'est pas installé. Toute mutation de palier/solde est déléguée à
`services.appliquer_offre`, qui garde solde et journal cohérents.

Le webhook résout l'élève par `stripe_customer_id` (posé avant le Checkout) et l'offre par
le `stripe_price_id` porté par l'abonnement Stripe — ce qui gère nativement les montées de
gamme. Événements traités : confirmation de paiement, renouvellement, impayé, résiliation.
"""

from __future__ import annotations

from datetime import datetime, timezone

from django.conf import settings
from django.contrib.auth.models import User

from .models import Abonnement, Offre


class StripeNonConfigure(Exception):
    """STRIPE_SECRET_KEY absente : la facturation en ligne est désactivée."""


def _stripe():
    if not settings.STRIPE_SECRET_KEY:
        raise StripeNonConfigure("STRIPE_SECRET_KEY n'est pas définie.")
    import stripe

    stripe.api_key = settings.STRIPE_SECRET_KEY
    return stripe


def _client_id(user: User, abonnement: Abonnement) -> str:
    """Renvoie l'id client Stripe de l'élève, en le créant au besoin (et en le mémorisant)."""
    if abonnement.stripe_customer_id:
        return abonnement.stripe_customer_id
    stripe = _stripe()
    client = stripe.Customer.create(email=user.email or None, metadata={"user_id": user.id})
    abonnement.stripe_customer_id = client.id
    abonnement.save(update_fields=["stripe_customer_id", "updated_at"])
    return client.id


def creer_session_checkout(user: User, offre: Offre) -> str:
    """Ouvre une session Checkout (mode abonnement) pour `offre` ; renvoie son URL.

    Marque l'abonnement « en attente » jusqu'à la confirmation par le webhook.
    """
    if offre.est_gratuite or not offre.stripe_price_id:
        raise ValueError(f"L'offre {offre.code!r} n'est pas un palier payant Stripe.")
    stripe = _stripe()
    abonnement, _ = Abonnement.objects.get_or_create(
        user=user, defaults={"offre": Offre.objects.filter(code=Offre.GRATUIT).first()}
    )
    customer_id = _client_id(user, abonnement)
    session = stripe.checkout.Session.create(
        mode="subscription",
        customer=customer_id,
        line_items=[{"price": offre.stripe_price_id, "quantity": 1}],
        success_url=settings.STRIPE_SUCCESS_URL,
        cancel_url=settings.STRIPE_CANCEL_URL,
        metadata={"user_id": user.id, "offre_code": offre.code},
    )
    abonnement.statut = Abonnement.EN_ATTENTE
    abonnement.save(update_fields=["statut", "updated_at"])
    return session.url


def _offre_depuis_subscription(sub) -> Offre | None:
    """Retrouve l'offre locale à partir du prix Stripe porté par l'abonnement."""
    items = (sub.get("items") or {}).get("data") or []
    for item in items:
        price_id = (item.get("price") or {}).get("id")
        if price_id:
            offre = Offre.objects.filter(stripe_price_id=price_id).first()
            if offre:
                return offre
    return None


def _user_depuis_customer(customer_id: str) -> User | None:
    ab = Abonnement.objects.filter(stripe_customer_id=customer_id).select_related("user").first()
    return ab.user if ab else None


def _fin_de_periode(sub) -> datetime | None:
    ts = sub.get("current_period_end")
    return datetime.fromtimestamp(ts, tz=timezone.utc) if ts else None


def _appliquer_subscription(sub, *, statut: str, recharger: bool) -> None:
    """Synchronise l'abonnement local sur l'état d'un objet subscription Stripe."""
    from . import services

    user = _user_depuis_customer(sub.get("customer"))
    offre = _offre_depuis_subscription(sub)
    if not user or not offre:
        return
    services.appliquer_offre(
        user, offre, statut=statut,
        stripe_subscription_id=sub.get("id"),
        periode_fin=_fin_de_periode(sub),
        recharger=recharger,
    )


def _resilier(sub) -> None:
    """Résiliation : retour au palier gratuit (et à son allocation)."""
    from . import services

    user = _user_depuis_customer(sub.get("customer"))
    gratuite = Offre.objects.filter(code=Offre.GRATUIT).first()
    if user and gratuite:
        services.appliquer_offre(user, gratuite, statut=Abonnement.ANNULE)


def gerer_webhook(payload: bytes, sig_header: str) -> dict:
    """Vérifie la signature, route l'événement, applique l'effet métier. Renvoie un résumé.

    Lève `ValueError` sur signature/charge invalide (→ 400 côté vue).
    """
    stripe = _stripe()
    if not settings.STRIPE_WEBHOOK_SECRET:
        raise StripeNonConfigure("STRIPE_WEBHOOK_SECRET n'est pas définie.")
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except Exception as exc:  # SignatureVerificationError, ValueError de parsing…
        raise ValueError(f"Webhook Stripe invalide : {exc}") from exc

    type_ = event["type"]
    objet = event["data"]["object"]

    if type_ == "checkout.session.completed":
        # Paiement confirmé : on récupère l'abonnement complet pour lire prix et période.
        sub_id = objet.get("subscription")
        if sub_id:
            sub = stripe.Subscription.retrieve(sub_id)
            _appliquer_subscription(sub, statut=Abonnement.ACTIF, recharger=True)
    elif type_ == "invoice.paid":
        # Renouvellement périodique : recharge l'allocation mensuelle.
        sub_id = objet.get("subscription")
        if sub_id:
            sub = stripe.Subscription.retrieve(sub_id)
            _appliquer_subscription(sub, statut=Abonnement.ACTIF, recharger=True)
    elif type_ == "customer.subscription.updated":
        statut_stripe = objet.get("status")
        if statut_stripe in ("active", "trialing"):
            _appliquer_subscription(objet, statut=Abonnement.ACTIF, recharger=False)
        elif statut_stripe in ("past_due", "unpaid"):
            _appliquer_subscription(objet, statut=Abonnement.IMPAYE, recharger=False)
        elif statut_stripe == "canceled":
            _resilier(objet)
    elif type_ == "customer.subscription.deleted":
        _resilier(objet)

    return {"recu": True, "type": type_}
