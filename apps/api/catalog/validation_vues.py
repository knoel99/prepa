"""Validation d'un corrigé. Lecture publique, écriture réservée au rôle vérifié.

Le contrôle est ici, pas seulement dans le navigateur. La réponse publique
ne porte que la date : pas de nom, pas d'adresse.
"""

from __future__ import annotations

from comptes.role import ROLE_VERIFIE, role_de
from config.limitation import LectureAnonyme, MarquePortee
from django.db import IntegrityError, transaction
from django.http import Http404
from django.utils import timezone
from rest_framework.permissions import AllowAny, BasePermission
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication

from catalog.corpus_v1 import filtrer_v1
from catalog.models import ExamContext, GeneratedCopy, ValidationCorrige
from catalog.views import epreuve_par_slug


class RoleVerifie(BasePermission):
    message = "La validation d'un corrigé est réservée à un compte vérifié."

    def has_permission(self, request, view) -> bool:
        user = request.user
        return bool(
            user and user.is_authenticated and user.is_active and role_de(user) == ROLE_VERIFIE
        )


class ValidationEcriture(MarquePortee, UserRateThrottle):
    scope = "validation"


def _sans_cache(response):
    response["Cache-Control"] = "no-store"
    return response


def _epreuve(slug: str) -> ExamContext:
    epreuve = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
    if epreuve is None:
        raise Http404
    return epreuve


def _copie_publiee(slug: str, copie_id: int) -> GeneratedCopy:
    epreuve = _epreuve(slug)
    copie = GeneratedCopy.objects.filter(pk=copie_id, epreuve=epreuve, published=True).first()
    if copie is None:
        raise Http404
    return copie


def _corps(validation: ValidationCorrige) -> dict:
    return {"copie_id": validation.copie_id, "validee_le": validation.validee_le}


class ValidationsEpreuveView(APIView):
    """Validations actives d'une épreuve. Pas de cache : le badge suit l'annulation."""

    authentication_classes: list = []
    permission_classes = [AllowAny]
    throttle_classes = [LectureAnonyme]

    def get(self, request, slug: str):
        epreuve = _epreuve(slug)
        lignes = ValidationCorrige.objects.filter(
            copie__epreuve=epreuve,
            copie__published=True,
            copie__avec_rapport_jury=True,
            annulee_le__isnull=True,
        ).order_by("copie_id")
        return _sans_cache(Response({"copies": [_corps(ligne) for ligne in lignes]}))


class ValidationCopieView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RoleVerifie]
    throttle_classes = [ValidationEcriture]

    def post(self, request, slug: str, copie_id: int):
        copie = _copie_publiee(slug, copie_id)
        if not copie.avec_rapport_jury:
            return _sans_cache(
                Response(
                    {"detail": "Seuls les corrigés peuvent être validés."},
                    status=400,
                )
            )
        existante = ValidationCorrige.objects.filter(copie=copie, annulee_le__isnull=True).first()
        if existante is not None:
            return _sans_cache(Response(_corps(existante), status=200))
        try:
            with transaction.atomic():
                creee = ValidationCorrige.objects.create(
                    copie=copie,
                    validateur=request.user,
                    validee_le=timezone.now(),
                )
        except IntegrityError:
            creee = ValidationCorrige.objects.get(copie=copie, annulee_le__isnull=True)
            return _sans_cache(Response(_corps(creee), status=200))
        return _sans_cache(Response(_corps(creee), status=201))

    def delete(self, request, slug: str, copie_id: int):
        copie = _copie_publiee(slug, copie_id)
        active = ValidationCorrige.objects.filter(copie=copie, annulee_le__isnull=True).first()
        if active is None:
            return _sans_cache(Response({"detail": "Aucune validation à annuler."}, status=404))
        active.annulee_le = timezone.now()
        active.annulee_par = request.user
        active.save(update_fields=["annulee_le", "annulee_par"])
        return _sans_cache(Response(status=204))
