"""Jeton de réinitialisation du mot de passe : signé, à usage unique, avec expiration.

Même mécanique que la confirmation d'adresse (`jeton_email`). La durée de vie
est celle de `VERIFICATION_EMAIL_MAX_AGE_SECONDS`. Le secret voyage dans la
signature ; la base ne garde que son empreinte.
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.password_validation import validate_password
from django.core import signing
from django.db import transaction
from django.utils import timezone

from .models import JetonReinitialisation

SALT = "comptes.reinitialisation-mot-de-passe"
_MAX_JETON = 2000


class JetonInvalide(Exception):
    """Lien absent, altéré, expiré, déjà utilisé, ou compte inactif."""


def _empreinte(secret: str) -> str:
    return hashlib.sha256(secret.encode("utf-8")).hexdigest()


def emettre_jeton(user) -> str:
    """Invalide les liens encore ouverts et signe un nouveau secret."""
    email = (user.email or "").strip().lower()
    secret = secrets.token_urlsafe(32)
    maintenant = timezone.now()
    with transaction.atomic():
        # Deux demandes simultanées pour le même compte : sans ce verrou, chacune
        # invalide avant que l'autre ait validé son INSERT, et deux liens restent
        # ouverts (contre-exemple de tests/formel/test_jetons_modele.py).
        type(user).objects.select_for_update().filter(pk=user.pk).first()
        JetonReinitialisation.objects.filter(user=user, utilise_le__isnull=True).update(
            utilise_le=maintenant
        )
        ligne = JetonReinitialisation.objects.create(
            user=user,
            empreinte=_empreinte(secret),
            email=email,
            expire_le=maintenant + timedelta(seconds=settings.VERIFICATION_EMAIL_MAX_AGE_SECONDS),
        )
    return signing.dumps({"id": ligne.pk, "secret": secret}, salt=SALT)


def invalider_ouverts(user) -> None:
    """Le lien n'a pas été envoyé : il ne doit pas rester utilisable."""
    JetonReinitialisation.objects.filter(user=user, utilise_le__isnull=True).update(
        utilise_le=timezone.now()
    )


def appliquer(brut, mot_de_passe: str):
    """Pose le mot de passe si le lien est valable.

    Un mot de passe refusé par les validateurs ne consomme pas le jeton :
    le lien peut reservir tant qu'il n'est pas expiré.
    """
    ligne, user = _ouvrir(brut)
    validate_password(mot_de_passe, user=user)
    maintenant = timezone.now()
    with transaction.atomic():
        pris = JetonReinitialisation.objects.filter(pk=ligne.pk, utilise_le__isnull=True).update(
            utilise_le=maintenant
        )
        if pris != 1:
            raise JetonInvalide
        user.refresh_from_db()
        email = (user.email or "").strip().lower()
        if not user.is_active or email != ligne.email or not user.has_usable_password():
            raise JetonInvalide
        user.set_password(mot_de_passe)
        user.save(update_fields=["password"])
    return user


def _ouvrir(brut):
    if not isinstance(brut, str) or not brut or len(brut) > _MAX_JETON:
        raise JetonInvalide
    try:
        charge = signing.loads(
            brut,
            salt=SALT,
            max_age=settings.VERIFICATION_EMAIL_MAX_AGE_SECONDS,
        )
    except signing.BadSignature as exc:
        raise JetonInvalide from exc
    if not isinstance(charge, dict):
        raise JetonInvalide
    identifiant = charge.get("id")
    secret = charge.get("secret")
    if isinstance(identifiant, str) and identifiant.isdigit():
        identifiant = int(identifiant)
    if not isinstance(identifiant, int) or not isinstance(secret, str) or not secret:
        raise JetonInvalide
    try:
        ligne = JetonReinitialisation.objects.select_related("user").get(pk=identifiant)
    except JetonReinitialisation.DoesNotExist as exc:
        raise JetonInvalide from exc
    if not hmac.compare_digest(ligne.empreinte, _empreinte(secret)):
        raise JetonInvalide
    if ligne.utilise_le is not None or ligne.expire_le <= timezone.now():
        raise JetonInvalide
    user = ligne.user
    if not user.is_active:
        raise JetonInvalide
    email = (user.email or "").strip().lower()
    if email != ligne.email:
        raise JetonInvalide
    return ligne, user
