"""Ouvre ou crée un compte à partir d'un sujet déjà vérifié.

Le rattachement quand l'e-mail est déjà connu n'est pas implémenté : c'est
une hypothèse ouverte, pas une décision. On ne relie rien et on ne crée pas
de second compte.
"""

from __future__ import annotations

from django.contrib.auth import get_user_model
from django.contrib.auth.models import update_last_login
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from rest_framework_simplejwt.settings import api_settings

from .models import IdentiteExterne
from .serializers import JetonSerializer

User = get_user_model()

FOURNISSEURS = ("google", "apple", "github", "openai")


class FournisseurIndisponible(Exception):
    """Les identifiants de ce fournisseur manquent. Les autres restent ouverts."""


class VerificationFournisseurEchouee(Exception):
    """Code, état ou jeton rejeté. Aucune session n'est émise."""


class EmailFournisseurAbsent(Exception):
    """Pas d'e-mail pour créer le compte. Le sujet n'est pas enregistré."""


class RattachementNonImplemente(Exception):
    """Un compte local a déjà cet e-mail. On ne le rattache pas."""


def emettre_jetons(user) -> dict:
    if api_settings.UPDATE_LAST_LOGIN:
        update_last_login(None, user)
    rafraichissement = JetonSerializer.get_token(user)
    return {
        "access": str(rafraichissement.access_token),
        "refresh": str(rafraichissement),
        "mot_de_passe": user.has_usable_password(),
    }


def _email_utilisable(brut: str | None) -> str | None:
    if not isinstance(brut, str):
        return None
    email = brut.strip().lower()
    if not email or len(email) > 150:
        return None
    try:
        validate_email(email)
    except ValidationError:
        return None
    return email


def resoudre_compte(
    *,
    fournisseur: str,
    emetteur: str,
    identifiant_client: str,
    sujet: str,
    email: str | None,
) -> User:
    if fournisseur not in FOURNISSEURS or not emetteur or not identifiant_client or not sujet:
        raise VerificationFournisseurEchouee
    deja = (
        IdentiteExterne.objects.select_related("user")
        .filter(
            fournisseur=fournisseur,
            emetteur=emetteur,
            identifiant_client=identifiant_client,
            sujet=sujet,
        )
        .first()
    )
    if deja is not None:
        if not deja.user.is_active:
            raise VerificationFournisseurEchouee
        return deja.user

    adresse = _email_utilisable(email)
    if adresse is None:
        raise EmailFournisseurAbsent
    if (
        User.objects.filter(email__iexact=adresse).exists()
        or User.objects.filter(username__iexact=adresse).exists()
    ):
        raise RattachementNonImplemente

    try:
        with transaction.atomic():
            if User.objects.filter(email__iexact=adresse).exists():
                raise RattachementNonImplemente
            user = User(username=adresse, email=adresse, is_active=True, is_staff=False)
            user.set_unusable_password()
            user.save()
            IdentiteExterne.objects.create(
                user=user,
                fournisseur=fournisseur,
                emetteur=emetteur,
                identifiant_client=identifiant_client,
                sujet=sujet,
            )
    except IntegrityError:
        deja = (
            IdentiteExterne.objects.select_related("user")
            .filter(
                fournisseur=fournisseur,
                emetteur=emetteur,
                identifiant_client=identifiant_client,
                sujet=sujet,
            )
            .first()
        )
        if deja is not None and deja.user.is_active:
            return deja.user
        raise RattachementNonImplemente from None
    return user
