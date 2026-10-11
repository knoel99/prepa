"""Réglages Stripe lus dans Django. Le SDK n'est pas importé ici.

``STRIPE_MODE`` vaut ``test`` par défaut. En test, une clé ``sk_live_`` empêche
le démarrage ; en ``live``, une clé ``sk_test_`` l'empêche. Une clé vide laisse
le paiement fermé. Sans le jeu complet (secret de webhook et trois prix), les
boutons des tarifs ne s'activent pas.
"""

from __future__ import annotations

import logging

from django.core.exceptions import ImproperlyConfigured

log = logging.getLogger(__name__)

FORFAITS_PAYANTS = ("pro", "max5", "max20")
MODES = ("test", "live")

_ATTRIBUT_PRIX = {
    "pro": "STRIPE_PRICE_PRO",
    "max5": "STRIPE_PRICE_MAX5",
    "max20": "STRIPE_PRICE_MAX20",
}
_PREFIXE = {"test": "sk_test_", "live": "sk_live_"}


def verifier_cle(mode: str | None, cle: str | None) -> str:
    """Retourne ``test`` ou ``live``. Lève si le préfixe contredit le mode.

    Une clé vide est acceptée. Le message ne contient pas la clé, ni la valeur
    brute d'un mode illisible.
    """
    brut = (mode or "").strip().lower()
    if not brut:
        brut = "test"
    if brut not in MODES:
        raise ImproperlyConfigured("STRIPE_MODE doit valoir test ou live.")
    secret = (cle or "").strip()
    if brut == "test" and secret.startswith("sk_live_"):
        raise ImproperlyConfigured("STRIPE_MODE=test : une clé sk_live_ est refusée.")
    if brut == "live" and secret.startswith("sk_test_"):
        raise ImproperlyConfigured("STRIPE_MODE=live : une clé sk_test_ est refusée.")
    return brut


def journaliser_mode(mode: str) -> None:
    """Écrit le mode au journal. N'accepte que ``test`` ou ``live``."""
    if mode not in MODES:
        return
    log.info("Stripe : mode %s.", mode)


def paiement_ouvert() -> bool:
    """Vrai si la clé a le préfixe du mode et que webhook et prix sont posés."""
    from django.conf import settings

    mode = (getattr(settings, "STRIPE_MODE", "") or "test").strip().lower()
    cle = (settings.STRIPE_SECRET_KEY or "").strip()
    prefixe = _PREFIXE.get(mode, "sk_test_")
    if not cle.startswith(prefixe):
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
