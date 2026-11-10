"""Envoi des liens de compte via le backend e-mail Django.

Console en développement, locmem dans les tests, SMTP si `EMAIL_HOST` est posé.
Aucun service tiers n'est appelé ici. Un échec d'envoi remonte à l'appelant :
la vue répond alors 503, sans prétendre que le message est parti.
"""

from __future__ import annotations

from urllib.parse import quote

from django.conf import settings
from django.core.mail import send_mail


def _duree_lien() -> str:
    """Même durée que la signature du jeton de confirmation."""
    heures = max(1, settings.VERIFICATION_EMAIL_MAX_AGE_SECONDS // 3600)
    return "1 heure" if heures == 1 else f"{heures} heures"


def envoyer_lien_confirmation(user, jeton: str) -> None:
    origine = settings.BELLECOPIE_ORIGINE_PUBLIQUE.rstrip("/")
    lien = f"{origine}/compte/verification?jeton={quote(jeton, safe='')}"
    duree = _duree_lien()
    send_mail(
        subject=f"Confirmez votre adresse — {settings.BELLECOPIE_MARQUE}",
        message=(
            "Bonjour,\n\n"
            f"Pour attribuer le rôle vérifié à votre compte {settings.BELLECOPIE_MARQUE}, "
            "ouvrez ce lien puis confirmez qu'il s'agit bien de votre adresse :\n\n"
            f"{lien}\n\n"
            f"Le lien expire dans {duree} et ne sert qu'une fois.\n"
            "Si vous n'avez pas demandé cette confirmation, ignorez ce message.\n"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )


def envoyer_lien_reinitialisation(user, jeton: str) -> None:
    origine = settings.BELLECOPIE_ORIGINE_PUBLIQUE.rstrip("/")
    lien = f"{origine}/compte/reinitialisation?jeton={quote(jeton, safe='')}"
    duree = _duree_lien()
    send_mail(
        subject=f"Réinitialisation du mot de passe — {settings.BELLECOPIE_MARQUE}",
        message=(
            "Bonjour,\n\n"
            "Pour choisir un nouveau mot de passe sur "
            f"{settings.BELLECOPIE_MARQUE}, ouvrez ce lien :\n\n"
            f"{lien}\n\n"
            f"Le lien expire dans {duree} et ne sert qu'une fois.\n"
            "Si vous n'avez pas demandé cette réinitialisation, ignorez ce message.\n"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
