"""Dépôts d'un compte, sous /api/catalog/depots/ (secret du front).

Lecture et écriture exigent le jeton d'accès. Un dépôt n'est visible que par
son auteur : un autre compte reçoit 404. `Cache-Control: no-store`.

`DEPOT_PLANIFICATION=inline` note avant la réponse. `file` laisse `en_file`
pour `manage.py noter_depots`.
"""

from __future__ import annotations

from config.limitation import LectureAnonyme, MarquePortee
from django.conf import settings
from rest_framework import generics, status
from rest_framework.permissions import SAFE_METHODS, BasePermission
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import Depot
from .notation import noter_depot
from .reception import lire_saisie
from .serializers import DepotDetailSerializer, DepotResumeSerializer


class CompteActif(BasePermission):
    """Compte ouvert. Un jeton absent ou refusé par SimpleJWT répond déjà 401."""

    def has_permission(self, request, view) -> bool:
        user = request.user
        return bool(user and user.is_authenticated and user.is_active)


class EcritureDepot(MarquePortee, UserRateThrottle):
    """Plafond par compte : toutes les requêtes arrivent de la même IP (le BFF)."""

    scope = "depot"


class _ReponsePrivee:
    authentication_classes = [JWTAuthentication]
    permission_classes = [CompteActif]

    def get_throttles(self):
        if self.request.method in SAFE_METHODS:
            return [LectureAnonyme()]
        return [EcritureDepot()]

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response["Cache-Control"] = "no-store"
        return response


class DepotsView(_ReponsePrivee, generics.ListCreateAPIView):
    """GET : les dépôts du compte. POST : un dépôt, voie IA."""

    def get_queryset(self):
        return Depot.objects.filter(auteur=self.request.user)

    def get_serializer_class(self):
        if self.request.method == "POST":
            return DepotDetailSerializer
        return DepotResumeSerializer

    def create(self, request, *args, **kwargs):
        saisie = lire_saisie(request)
        depot = Depot.objects.create(
            auteur=request.user,
            epreuve_slug=saisie.epreuve.slug,
            voie="ia",
            format_source=saisie.format_source,
            nom_fichier=saisie.nom_fichier,
            contenu=saisie.contenu,
            statut="en_file",
        )
        if getattr(settings, "DEPOT_PLANIFICATION", "inline") == "inline":
            noter_depot(depot.pk)
            depot.refresh_from_db()
        return Response(DepotDetailSerializer(depot).data, status=status.HTTP_201_CREATED)


class DepotView(_ReponsePrivee, generics.RetrieveAPIView):
    """GET : un dépôt du compte, texte et verdict compris."""

    serializer_class = DepotDetailSerializer

    def get_queryset(self):
        return Depot.objects.filter(auteur=self.request.user)
