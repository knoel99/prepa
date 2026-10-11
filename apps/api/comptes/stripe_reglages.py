"""Réglages Stripe lus dans Django. Le SDK n'est pas importé ici.

Une clé ``sk_live_`` est refusée au chargement des réglages : le process ne
démarre pas. Sans clé, ou sans le jeu complet (secret de webhook et trois
prix), le paiement reste fermé et les boutons des tarifs ne s'activent pas.
"""

from __future__ import annotations

from django.core.exceptions import ImproperlyConfigured

FORFAITS_PAYANTS = ("pro", "max5", "max20")

_ATTRIBUT_PRIX = {
    "pro": "STRIPE_PRICE_PRO",
    "max5": "STRIPE_PRICE_MAX5",
    "max20": "STRIPE_PRICE_MAX20",
}


def refuser_cle_live(cle: str) -> None:
    """Lève si la clé secrète est une clé live. N'écrit pas la clé dans le message."""
    if (cle or "").strip().startswith("sk_live_"):
        raise ImproperlyConfigured(
            "STRIPE_SECRET_KEY : une clé sk_live_ est refusée. "
            "Seul le mode test (sk_test_) est accepté."
        )


def paiement_ouvert() -> bool:
    """Vrai si la clé est de test et que le webhook et les trois prix sont posés."""
    from django.conf import settings

    cle = (settings.STRIPE_SECRET_KEY or "").strip()
    if not cle.startswith("sk_test_"):
        return False
    if not (settings.STRIPE_WEBHOOK_SECRET or "").strip():
        return False
    return all(prix_de(forfait) for forfait in FORFAITS_PAYANTS)


def prix_de(forfait: str) -> str:
    from django.conf import settings

    nom = _ATTRIBUT_PRIX.get(forfait)
    if not nom:
        return ""
    return (getattr(settings, nom, "") or "").strip()


def forfait_du_prix(price_id: str) -> str:
    """Identifiant interne du prix Stripe, ou une chaîne vide si inconnu."""
    identifiant = (price_id or "").strip()
    if not identifiant:
        return ""
    for forfait in FORFAITS_PAYANTS:
        if prix_de(forfait) == identifiant:
            return forfait
    return ""
