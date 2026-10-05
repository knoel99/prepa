"""Rôle produit porté par le jeton.

`etudiant` est le rôle d'un compte sans adresse confirmée.
`verifie` n'est posé qu'après le clic sur le lien, et seulement si le domaine
de l'adresse figure encore dans la liste autorisée.
"""

from __future__ import annotations

ROLE_ETUDIANT = "etudiant"
ROLE_VERIFIE = "verifie"


def role_de(user) -> str:
    """Rôle courant, lu en base. Le claim du jeton peut être en retard."""
    if user is None or not getattr(user, "is_authenticated", False) or not user.is_active:
        return ROLE_ETUDIANT
    from .domaines import email_autorise
    from .models import VerificationEmail

    verification = VerificationEmail.objects.filter(user_id=user.pk).first()
    if verification is None:
        return ROLE_ETUDIANT
    email = (user.email or "").strip().lower()
    if email != verification.email or not email_autorise(email):
        return ROLE_ETUDIANT
    return ROLE_VERIFIE
