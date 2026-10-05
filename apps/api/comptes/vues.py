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

from .config_fournisseurs import config_fournisseurs
from .identite import (
    EmailFournisseurAbsent,
    FournisseurIndisponible,
    RattachementNonImplemente,
    VerificationFournisseurEchouee,
    emettre_jetons,
)
from .role import ROLE_ETUDIANT
from .serializers import InscriptionSerializer, JetonSerializer
from .verification import (
    terminer_apple,
    terminer_github,
    terminer_google,
    terminer_openai,
    url_autorisation_github,
    url_autorisation_openai,
)

_ERREURS_FOURNISSEUR = (
    FournisseurIndisponible,
    VerificationFournisseurEchouee,
    EmailFournisseurAbsent,
    RattachementNonImplemente,
)

try:
    from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
except ImportError:  # pragma: no cover - l'app blacklist est installée en V1
    BlacklistedToken = None
    OutstandingToken = None


class PorteeAuth(AnonRateThrottle):
    scope = "auth"


class VueInterne(APIView):
    """Hors DEBUG, l'URL publique (proxy Render, X-Forwarded-For) ne sert pas l'auth.

    Le BFF joint le réseau privé (sans cet en-tête) ou présente
    ``X-Bellecopie-Front`` (même secret que le catalogue) si un proxy
    a posé X-Forwarded-For — ex. API_ORIGIN encore sur l'URL publique.
    """

    # JWTAuthentication fournit l'en-tête WWW-Authenticate : DRF laisse alors
    # les identifiants invalides en 401 (sinon il les rabat en 403).
    authentication_classes = [JWTAuthentication]
    permission_classes = [AllowAny]
    throttle_classes = [PorteeAuth]

    def initial(self, request, *args, **kwargs):
        if not settings.DEBUG and request.META.get("HTTP_X_FORWARDED_FOR"):
            from catalog.middleware import entete_accepte

            if not entete_accepte(request):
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
                "fournisseurs": sorted(
                    user.identites_externes.values_list("fournisseur", flat=True)
                ),
            }
        )


def _revoquer_tout(user) -> None:
    if OutstandingToken is None or BlacklistedToken is None:
        return
    for en_cours in OutstandingToken.objects.filter(user=user):
        BlacklistedToken.objects.get_or_create(token=en_cours)


class SuppressionView(_VueCompte):
    def delete(self, request):
        user = request.user
        if user.has_usable_password():
            mot_de_passe = request.data.get("password") or ""
            if not user.check_password(mot_de_passe):
                return Response(
                    {"detail": "Mot de passe incorrect."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        elif request.data.get("confirmation") != "supprimer":
            return Response(
                {"detail": "Confirmez la suppression du compte."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        _revoquer_tout(user)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


def _erreur_fournisseur(exc: Exception) -> Response:
    if isinstance(exc, FournisseurIndisponible):
        return Response(
            {
                "detail": "Ce fournisseur n'est pas configuré.",
                "code": "fournisseur_absent",
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    if isinstance(exc, RattachementNonImplemente):
        return Response(
            {
                "detail": (
                    "Un compte existe déjà avec cette adresse. Le rattachement d'un "
                    "fournisseur à un compte existant n'est pas implémenté."
                ),
                "code": "rattachement_non_implemente",
            },
            status=status.HTTP_409_CONFLICT,
        )
    if isinstance(exc, EmailFournisseurAbsent):
        return Response(
            {
                "detail": (
                    "Le fournisseur n'a pas transmis d'e-mail utilisable. "
                    "Aucun compte n'est créé, et aucun rattachement n'est tenté."
                ),
                "code": "email_absent",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    if isinstance(exc, VerificationFournisseurEchouee):
        return Response(
            {
                "detail": "La connexion avec ce fournisseur a échoué.",
                "code": "verification",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    raise exc


class ConfigFournisseursView(VueInterne):
    """Quels boutons afficher. Jamais de secret dans cette réponse."""

    def get(self, request):
        cfg = config_fournisseurs()
        return Response(
            {
                "google": {"client_id": cfg.google_client_id} if cfg.google_pret else None,
                "apple": {"client_id": cfg.apple_client_id} if cfg.apple_pret else None,
                "github": cfg.github_pret,
                "openai": cfg.openai_pret,
            }
        )


class _VueCode(VueInterne):
    def _repondre(self, exc: Exception) -> Response:
        return _erreur_fournisseur(exc)


class GoogleView(_VueCode):
    def post(self, request):
        try:
            user = terminer_google(request.data.get("credential") or "")
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class AppleView(_VueCode):
    def post(self, request):
        try:
            user = terminer_apple(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("nonce") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class GitHubAutoriserView(_VueCode):
    def post(self, request):
        try:
            url = url_autorisation_github(
                request.data.get("state") or "",
                request.data.get("code_challenge") or "",
                request.data.get("redirect_uri") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response({"url": url})


class GitHubView(_VueCode):
    def post(self, request):
        try:
            user = terminer_github(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("code_verifier") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class OpenAIAutoriserView(_VueCode):
    def post(self, request):
        try:
            url = url_autorisation_openai(
                request.data.get("state") or "",
                request.data.get("code_challenge") or "",
                request.data.get("nonce") or "",
                request.data.get("redirect_uri") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response({"url": url})


class OpenAIView(_VueCode):
    def post(self, request):
        try:
            user = terminer_openai(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("code_verifier") or "",
                request.data.get("nonce") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))
