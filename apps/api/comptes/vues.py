"""Vues d'identité. Le navigateur ne les appelle pas : le BFF Next, en interne."""

from __future__ import annotations

from contextlib import suppress

from django.conf import settings
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView

from .role import ROLE_ETUDIANT
from .serializers import InscriptionSerializer, JetonSerializer

try:
    from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
except ImportError:  # pragma: no cover - l'app blacklist est installée en V1
    BlacklistedToken = None
    OutstandingToken = None


class PorteeAuth(AnonRateThrottle):
    scope = "auth"


class VueInterne(APIView):
    """Hors DEBUG, l'URL publique (proxy Render, X-Forwarded-For) ne sert pas l'auth.

    Le BFF joint le réseau privé, qui n'ajoute pas cet en-tête.
    """

    # JWTAuthentication fournit l'en-tête WWW-Authenticate : DRF laisse alors
    # les identifiants invalides en 401 (sinon il les rabat en 403).
    authentication_classes = [JWTAuthentication]
    permission_classes = [AllowAny]
    throttle_classes = [PorteeAuth]

    def initial(self, request, *args, **kwargs):
        if not settings.DEBUG and request.META.get("HTTP_X_FORWARDED_FOR"):
            raise PermissionDenied(
                "L'authentification se fait via le site, pas sur l'URL publique de l'API."
            )
        super().initial(request, *args, **kwargs)


class InscriptionView(VueInterne):
    def post(self, request):
        serializer = InscriptionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"id": user.pk, "role": ROLE_ETUDIANT}, status=status.HTTP_201_CREATED)


class JetonView(VueInterne):
    def post(self, request):
        serializer = JetonSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class RafraichirView(VueInterne, TokenRefreshView):
    """Rotation + blacklist de l'ancien refresh (réglages SIMPLE_JWT)."""


class RevoquerView(VueInterne):
    def post(self, request):
        brut = request.data.get("refresh")
        if brut:
            with suppress(TokenError):
                RefreshToken(brut).blacklist()
        return Response(status=status.HTTP_204_NO_CONTENT)


class _VueCompte(VueInterne):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    throttle_classes: list = []


class MoiView(_VueCompte):
    """Session lisible par le BFF : identifiant et rôle, pas l'e-mail."""

    def get(self, request):
        return Response({"id": request.user.pk, "role": ROLE_ETUDIANT})


class ExportView(_VueCompte):
    def get(self, request):
        user = request.user
        return Response(
            {
                "id": user.pk,
                "email": user.email,
                "role": ROLE_ETUDIANT,
                "actif": user.is_active,
                "date_inscription": user.date_joined,
                "derniere_connexion": user.last_login,
            }
        )


def _revoquer_tout(user) -> None:
    if OutstandingToken is None or BlacklistedToken is None:
        return
    for en_cours in OutstandingToken.objects.filter(user=user):
        BlacklistedToken.objects.get_or_create(token=en_cours)


class SuppressionView(_VueCompte):
    def delete(self, request):
        mot_de_passe = request.data.get("password") or ""
        if not request.user.check_password(mot_de_passe):
            return Response(
                {"detail": "Mot de passe incorrect."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user = request.user
        _revoquer_tout(user)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
