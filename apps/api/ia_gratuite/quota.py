"""Plafond du jour pour la clé OpenRouter unique du site.

Les forfaits payants passent par la même clé et les mêmes compteurs.
Au plafond, rien ne part : ce n'est pas un volume illimité.

OpenRouter compte les modèles ``:free`` pour toute la clé : 20 requêtes par
minute, 50 par jour, ou 1 000 par jour si la clé a au moins 10 crédits.
Le throttle DRF reste par compte et par minute. Ici, deux compteurs en plus,
partagés par les workers (une table, pas le cache mémoire du process) :

- le site, ``BELLECOPIE_OPENROUTER_PLAFOND_JOUR`` (défaut 50) ;
- chaque compte, ``BELLECOPIE_OPENROUTER_QUOTA_COMPTE_JOUR`` (défaut 10).

Le compteur avance avant l'appel HTTP. Au plafond, rien ne part.
"""

from __future__ import annotations

from django.db import IntegrityError, transaction
from django.db.models import F
from django.utils import timezone

from ia_gratuite.client import IaGratuiteErreur, reglage
from ia_gratuite.models import ConsommationJour

PLAFOND_JOUR_DEFAUT = 50
QUOTA_COMPTE_DEFAUT = 10
_PORTEE_SITE = "site"
_PORTEE_COMPTE = "compte"

MSG_SITE = "Le modèle gratuit a atteint son plafond pour aujourd'hui. Revenez demain."
MSG_COMPTE = "Vous avez atteint votre quota pour aujourd'hui. Revenez demain."


class PlafondJour(IaGratuiteErreur):
    """Le jour est plein, pour le site ou pour ce compte."""

    statut = 429


def jour_courant():
    return timezone.localdate()


def _entier(nom: str, defaut: int) -> int:
    brut = reglage(nom)
    if not brut:
        return defaut
    try:
        valeur = int(brut)
    except ValueError:
        return defaut
    if valeur < 0:
        return defaut
    return valeur


def _monter(jour, portee: str, compte: str, plafond: int) -> bool:
    """Ajoute un appel si le plafond le permet. Faux si le jour est déjà plein."""
    if plafond <= 0:
        return False
    filtre = {"jour": jour, "portee": portee, "compte": compte}
    if ConsommationJour.objects.filter(**filtre, appels__lt=plafond).update(appels=F("appels") + 1):
        return True
    if ConsommationJour.objects.filter(**filtre).exists():
        return False
    try:
        with transaction.atomic():
            ConsommationJour.objects.create(**filtre, appels=1)
    except IntegrityError:
        return bool(
            ConsommationJour.objects.filter(**filtre, appels__lt=plafond).update(
                appels=F("appels") + 1
            )
        )
    return True


def reserver(compte: str) -> None:
    """Réserve un appel pour ce compte et pour le site. Lève avant tout HTTP."""
    identifiant = str(compte).strip()
    if not identifiant:
        raise PlafondJour(MSG_COMPTE)
    jour = jour_courant()
    plafond = _entier("BELLECOPIE_OPENROUTER_PLAFOND_JOUR", PLAFOND_JOUR_DEFAUT)
    quota = _entier("BELLECOPIE_OPENROUTER_QUOTA_COMPTE_JOUR", QUOTA_COMPTE_DEFAUT)
    with transaction.atomic():
        if not _monter(jour, _PORTEE_SITE, "", plafond):
            raise PlafondJour(MSG_SITE)
        if not _monter(jour, _PORTEE_COMPTE, identifiant, quota):
            raise PlafondJour(MSG_COMPTE)


def reserver_repli() -> None:
    """Second appel HTTP (modèle de secours). Le quota du compte est déjà pris."""
    jour = jour_courant()
    plafond = _entier("BELLECOPIE_OPENROUTER_PLAFOND_JOUR", PLAFOND_JOUR_DEFAUT)
    with transaction.atomic():
        if not _monter(jour, _PORTEE_SITE, "", plafond):
            raise PlafondJour(MSG_SITE)
