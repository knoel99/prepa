"""Envoi du lien de confirmation via le backend e-mail Django.

Console en développement, locmem dans les tests, SMTP si `EMAIL_HOST` est posé.
Aucun service tiers n'est appelé ici.
"""

from __future__ import annotations

from urllib.parse import quote

from django.conf import settings
from django.core.mail import send_mail


def envoyer_lien_confirmation(user, jeton: str) -> None:
    origine = settings.BELLECOPIE_ORIGINE_PUBLIQUE.rstrip("/")
    lien = f"{origine}/compte/verification?jeton={quote(jeton, safe='')}"
    heures = max(1, settings.VERIFICATION_EMAIL_MAX_AGE_SECONDS // 3600)
    duree = "1 heure" if heures == 1 else f"{heures} heures"
    send_mail(
        subject="Confirmez votre adresse — La Belle Copie",
        message=(
            "Bonjour,\n\n"
            "Pour attribuer le rôle vérifié à votre compte La Belle Copie, "
            "ouvrez ce lien puis confirmez qu'il s'agit bien de votre adresse :\n\n"
            f"{lien}\n\n"
            f"Le lien expire dans {duree} et ne sert qu'une fois.\n"
            "Si vous n'avez pas demandé cette confirmation, ignorez ce message.\n"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
