"""API de facturation : tarifs publics, plan courant, ouverture de Checkout, webhook Stripe.

Le webhook est une **vue Django nue** (hors DRF) : décorée `csrf_exempt`, sans session ni
authentification — Stripe l'appelle de serveur à serveur et la sécurité repose sur la
vérification de signature (`STRIPE_WEBHOOK_SECRET`), pas sur le cookie de session.
"""

from __future__ import annotations

from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import services, stripe_service
from .models import Offre
from .serializers import MonPlanSerializer, OffreSerializer


class OffreListView(generics.ListAPIView):
    """Liste publique des paliers actifs (page tarifs)."""

    queryset = Offre.objects.filter(actif=True)
    serializer_class = OffreSerializer
    pagination_class = None


class MonPlanView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        abonnement = services.provisionner(request.user)  # idempotent : garantit l'existence
        portefeuille = request.user.portefeuille
        data = MonPlanSerializer(
            {
                "offre": abonnement.offre,
                "statut": abonnement.statut,
                "periode_fin": abonnement.periode_fin,
                "jetons": portefeuille.solde,
            }
        ).data
        return Response(data)


class CheckoutView(APIView):
    """Ouvre une session Stripe Checkout pour un palier payant ; renvoie son URL."""

    permission_classes = [IsAuthenticated]

    def post(self, request):
        code = request.data.get("offre")
        offre = Offre.objects.filter(code=code, actif=True).first()
        if not offre:
            return Response({"detail": "Offre inconnue."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            url = stripe_service.creer_session_checkout(request.user, offre)
        except stripe_service.StripeNonConfigure:
            return Response(
                {"detail": "Paiement en ligne indisponible."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"url": url})


@csrf_exempt
@require_POST
def webhook(request):
    """Réception des événements Stripe (paiement, renouvellement, impayé, résiliation)."""
    sig = request.META.get("HTTP_STRIPE_SIGNATURE", "")
    try:
        resume = stripe_service.gerer_webhook(request.body, sig)
    except stripe_service.StripeNonConfigure:
        return HttpResponse(status=503)
    except ValueError:
        return HttpResponse(status=400)
    return JsonResponse(resume)
