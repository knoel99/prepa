"""API des sujets d'entraînement, sous /api/catalog/entrainement/.

Le préfixe catalogue impose le secret du front. Lecture et écriture exigent
le jeton du compte : un sujet n'est visible que par son auteur. Les réponses
portent `Cache-Control: no-store`.
"""

from __future__ import annotations

import uuid

from django.db import transaction
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle
from rest_framework_simplejwt.authentication import JWTAuthentication

from .generateur import Demande, GenerationImpossible, Production, produire
from .models import SujetInedit
from .serializers import DemandeSujetSerializer, SujetDetailSerializer, SujetResumeSerializer
from .stockage import cle_inedit, deposer_inedit


class EcritureEntrainement(UserRateThrottle):
    """Plafond par compte : toutes les requêtes arrivent de la même IP (le BFF)."""

    scope = "entrainement"


class _VueSujet:
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_throttles(self):
        if self.request.method == "POST":
            return [EcritureEntrainement()]
        return [AnonRateThrottle()]

    def throttled(self, request, wait):
        from rest_framework.exceptions import Throttled

        if request.method == "POST":
            raise Throttled(detail="Trop de sujets d'affilée : réessayez dans une minute.")
        super().throttled(request, wait)

    def finalize_response(self, request, response, *args, **kwargs):
        response = super().finalize_response(request, response, *args, **kwargs)
        response["Cache-Control"] = "no-store"
        return response

    def get_queryset(self):
        return SujetInedit.objects.filter(auteur=self.request.user)


def _deposer(slug: str, produit: Production) -> bool:
    try:
        ecrit = deposer_inedit(cle_inedit(slug, "sujet"), produit.contenu)
        if produit.copie:
            deposer_inedit(cle_inedit(slug, "copie"), produit.copie)
        if produit.notice:
            deposer_inedit(cle_inedit(slug, "notice"), produit.notice)
    except OSError:
        return False
    return ecrit


@transaction.atomic
def enregistrer(user, demande: Demande, produit: Production) -> SujetInedit:
    slug = uuid.uuid4().hex
    meta = dict(produit.meta)
    meta["fichier"] = "disque" if _deposer(slug, produit) else "base"
    return SujetInedit.objects.create(
        slug=slug,
        auteur=user,
        epreuve=demande.epreuve,
        concours=produit.concours,
        filiere=produit.filiere,
        matiere=produit.matiere,
        annee=demande.annee,
        theme=demande.theme,
        contenu=produit.contenu,
        copie=produit.copie,
        notice=produit.notice,
        mode=produit.mode,
        cle_sujet=cle_inedit(slug, "sujet"),
        meta=meta,
    )


class SujetsView(_VueSujet, generics.ListCreateAPIView):
    serializer_class = SujetResumeSerializer

    def create(self, request, *args, **kwargs):
        saisie = DemandeSujetSerializer(data=request.data)
        saisie.is_valid(raise_exception=True)
        donnees = saisie.validated_data
        demande = Demande(
            epreuve=donnees["epreuve"],
            annee=donnees["annee"],
            theme=donnees.get("theme") or "",
        )
        try:
            produit = produire(demande, compte=str(request.user.pk))
        except GenerationImpossible as exc:
            return Response({"detail": str(exc)}, status=exc.statut)
        sujet = enregistrer(request.user, demande, produit)
        return Response(SujetDetailSerializer(sujet).data, status=status.HTTP_201_CREATED)


class SujetDetailView(_VueSujet, generics.RetrieveAPIView):
    serializer_class = SujetDetailSerializer
    lookup_field = "slug"
