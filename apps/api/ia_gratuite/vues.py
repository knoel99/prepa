"""Vues d'aide et de disponibilité, sous /api/catalog/ia/.

Le préfixe catalogue impose le secret du front. L'aide exige le compte :
le plafond DRF est par utilisateur, et le BFF partage une adresse.
"""

from __future__ import annotations

from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from .aide import DEMANDE_MAX, DocumentAideAbsent, ancre_valide, expliquer
from .client import IaGratuiteErreur, disponible


class AideEcriture(UserRateThrottle):
    """Plafond par compte. Toutes les requêtes arrivent du BFF, même adresse."""

    scope = "aide_ia"


class _SansCache:
    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response["Cache-Control"] = "no-store"
        return response

    def throttled(self, request, wait):
        from rest_framework.exceptions import Throttled

        raise Throttled(detail="Trop de demandes d'aide : réessayez dans une minute.")


class DisponibiliteView(_SansCache, APIView):
    """GET : la fonction est-elle armée ? Ni la clé, ni le nom du modèle."""

    authentication_classes: list = []
    permission_classes = [AllowAny]
    throttle_classes: list = []

    def get(self, request):
        return Response({"active": disponible()})


class AideView(_SansCache, APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    throttle_classes = [AideEcriture]

    def post(self, request):
        donnees = request.data if isinstance(request.data, dict) else {}
        slug = str(donnees.get("epreuve_slug") or "").strip()
        cible = str(donnees.get("cible") or "").strip()
        demande = str(donnees.get("demande") or "").strip()
        try:
            ancre = ancre_valide(str(donnees.get("ancre") or ""))
        except ValueError as exc:
            return Response({"ancre": [str(exc)]}, status=400)
        if not slug or len(slug) > 160:
            return Response({"epreuve_slug": ["Épreuve inconnue."]}, status=400)
        if cible not in {"corrige", "question"}:
            return Response(
                {"cible": ["Choisissez le corrigé ou une question du sujet."]},
                status=400,
            )
        if not demande:
            return Response({"demande": ["La question est vide."]}, status=400)
        if len(demande) > DEMANDE_MAX:
            return Response(
                {"demande": [f"Question trop longue ({DEMANDE_MAX} caractères au plus)."]},
                status=400,
            )
        try:
            reponse = expliquer(
                slug=slug,
                cible=cible,
                ancre=ancre,
                demande=demande,
                compte=str(request.user.pk),
            )
        except DocumentAideAbsent as exc:
            return Response({"detail": str(exc)}, status=404)
        except IaGratuiteErreur as exc:
            return Response({"detail": str(exc)}, status=exc.statut)
        return Response(
            {"reponse": reponse.texte, "modele": reponse.modele, "cible": cible},
            status=200,
        )
