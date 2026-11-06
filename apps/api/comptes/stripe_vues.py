"""Checkout, portail et webhook. Le SDK Stripe n'est importé que dans ``_sdk``.

Le webhook est une vue Django brute : le corps sert à la signature, et Stripe
n'a ni jeton, ni secret de front, ni jeton CSRF. Les autres vues passent par
le BFF, comme le reste des comptes.
"""

from __future__ import annotations

import json
import logging

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle

from .abonnement import (
    abonnement_en_cours,
    forfait_de,
    portail_disponible,
    statut_de,
    traiter,
)
from .stripe_reglages import FORFAITS_PAYANTS, normaliser_forfait, paiement_ouvert, prix_de
from .vues import _VueCompte

log = logging.getLogger(__name__)

_DELAI_STRIPE_SECONDES = 10


class PorteeAbonnement(UserRateThrottle):
    scope = "abonnement"


def _sdk():
    """Importe Stripe au premier paiement. Le process ne le charge pas au boot."""
    import stripe

    stripe.api_key = settings.STRIPE_SECRET_KEY
    stripe.max_network_retries = 1
    module = getattr(stripe, "_http_client", None)
    client = getattr(module, "RequestsClient", None) if module is not None else None
    if client is not None:
        stripe.default_http_client = client(timeout=_DELAI_STRIPE_SECONDES)
    return stripe


def _sans_cache(reponse):
    reponse["Cache-Control"] = "no-store"
    return reponse


@require_GET
def disponibilite(_request):
    """Drapeau public : les tarifs activent les boutons seulement si c'est vrai."""
    return _sans_cache(JsonResponse({"actif": paiement_ouvert()}))


@csrf_exempt
@require_POST
def webhook_stripe(request):
    secret = (settings.STRIPE_WEBHOOK_SECRET or "").strip()
    signature = request.META.get("HTTP_STRIPE_SIGNATURE") or ""
    if not secret or not signature:
        return _texte(400)
    try:
        _sdk().Webhook.construct_event(request.body, signature, secret)
        evenement = json.loads(request.body)
    except json.JSONDecodeError:
        return _texte(400)
    except Exception as exc:
        if type(exc).__name__ in {"SignatureVerificationError", "ValueError"}:
            return _texte(400)
        raise
    if not isinstance(evenement, dict):
        return _texte(400)
    try:
        traiter(evenement)
    except ValueError:
        return _texte(400)
    return _texte(200)


def _texte(status: int) -> HttpResponse:
    return _sans_cache(HttpResponse(status=status))


def _json(corps: dict, status: int = 200) -> Response:
    return _sans_cache(Response(corps, status=status))


def _origine() -> str:
    return settings.BELLECOPIE_ORIGINE_PUBLIQUE.rstrip("/")


def _url(session, prefixe: str) -> str:
    url = session.get("url") if isinstance(session, dict) else getattr(session, "url", None)
    if isinstance(url, str) and url.startswith(prefixe):
        return url
    return ""


class AbonnementView(_VueCompte):
    """Forfait lu en base. Le cookie de session ne le porte pas : le webhook le change."""

    def get(self, request):
        return _json(
            {
                "forfait": forfait_de(request.user),
                "statut": statut_de(request.user),
                "portail": portail_disponible(request.user),
            }
        )


class CheckoutView(_VueCompte):
    throttle_classes = [PorteeAbonnement]

    def post(self, request):
        if not paiement_ouvert():
            return _json({"detail": "Le paiement n'est pas ouvert."}, status=503)
        donnees = request.data if isinstance(request.data, dict) else {}
        forfait = normaliser_forfait(donnees.get("forfait"))
        if forfait not in FORFAITS_PAYANTS:
            return _json({"detail": "Forfait inconnu."}, status=400)
        if abonnement_en_cours(request.user):
            return _json(
                {"detail": "Un abonnement est déjà en cours. Le changement se fait sur le compte."},
                status=409,
            )
        prix = prix_de(forfait)
        if not prix:
            return _json({"detail": "Le paiement n'est pas ouvert."}, status=503)
        user = request.user
        params = {
            "mode": "subscription",
            "client_reference_id": str(user.pk),
            "line_items": [{"price": prix, "quantity": 1}],
            "success_url": f"{_origine()}/abonnement/merci?session_id={{CHECKOUT_SESSION_ID}}",
            "cancel_url": f"{_origine()}/abonnement/annule",
            "locale": "fr",
            "metadata": {"user_id": str(user.pk), "forfait": forfait},
            "subscription_data": {"metadata": {"user_id": str(user.pk), "forfait": forfait}},
        }
        client = ""
        if portail_disponible(user):
            from .models import Abonnement

            ligne = Abonnement.objects.filter(user=user).only("stripe_customer_id").first()
            client = ligne.stripe_customer_id if ligne else ""
        if client:
            params["customer"] = client
        elif user.email:
            params["customer_email"] = user.email
        try:
            session = _sdk().checkout.Session.create(**params)
        except Exception as exc:
            log.warning("Checkout Stripe indisponible (%s).", type(exc).__name__)
            return _json({"detail": "Le paiement est indisponible pour le moment."}, status=503)
        url = _url(session, "https://checkout.stripe.com/")
        if not url:
            log.warning("Checkout Stripe sans URL attendue.")
            return _json({"detail": "Le paiement est indisponible pour le moment."}, status=503)
        return _json({"url": url})


class PortailView(_VueCompte):
    throttle_classes = [PorteeAbonnement]

    def post(self, request):
        if not paiement_ouvert():
            return _json({"detail": "Le paiement n'est pas ouvert."}, status=503)
        if not portail_disponible(request.user):
            return _json({"detail": "Aucun abonnement à gérer."}, status=400)
        from .models import Abonnement

        ligne = Abonnement.objects.filter(user=request.user).only("stripe_customer_id").first()
        client = ligne.stripe_customer_id if ligne else ""
        if not client:
            return _json({"detail": "Aucun abonnement à gérer."}, status=400)
        try:
            session = _sdk().billing_portal.Session.create(
                customer=client,
                return_url=f"{_origine()}/compte",
            )
        except Exception as exc:
            log.warning("Portail Stripe indisponible (%s).", type(exc).__name__)
            return _json({"detail": "Le portail est indisponible pour le moment."}, status=503)
        url = _url(session, "https://billing.stripe.com/")
        if not url:
            log.warning("Portail Stripe sans URL attendue.")
            return _json({"detail": "Le portail est indisponible pour le moment."}, status=503)
        return _json({"url": url})
