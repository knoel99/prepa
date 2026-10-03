"""Réserve /api/catalog/ au serveur Next.

Le navigateur ne parle pas à Django : le front pose `X-Bellecopie-Front` avec
`BELLECOPIE_FRONT_SECRET`. L'en-tête manquant, différent, ou une variable vide
refusent la requête. Pas de repli sur AllowAny : les vues document et les
redirections sujet/rapport ne sont pas toutes des vues DRF.
"""

from __future__ import annotations

import hmac

from django.conf import settings
from django.http import JsonResponse

ENTETE_FRONT = "X-Bellecopie-Front"
_META_ENTETE = "HTTP_X_BELLECOPIE_FRONT"


def est_catalogue(chemin: str) -> bool:
    return chemin == "/api/catalog" or chemin.startswith("/api/catalog/")


def _secret() -> str:
    return (getattr(settings, "BELLECOPIE_FRONT_SECRET", "") or "").strip()


def entete_accepte(request) -> bool:
    """Vrai seulement si la variable est posée et l'en-tête lui correspond."""
    secret = _secret()
    if not secret:
        return False
    recu = request.META.get(_META_ENTETE) or ""
    if not isinstance(recu, str):
        return False
    recu = recu.strip()
    if not recu:
        return False
    return hmac.compare_digest(recu.encode(), secret.encode())


def _varier(reponse):
    """Lie le corps au secret pour un cache partagé.

    `Cache-Control: public` autorise ce cache. Sans Vary sur l'en-tête, il
    peut rejouer un 200 à un appelant qui ne le présente pas. Le nom de
    l'en-tête est public ; la valeur n'est pas recopiée dans la réponse.
    """
    existant = reponse.get("Vary")
    if not existant:
        reponse["Vary"] = ENTETE_FRONT
        return reponse
    noms = [morceau.strip().lower() for morceau in existant.split(",")]
    if ENTETE_FRONT.lower() not in noms:
        reponse["Vary"] = f"{existant}, {ENTETE_FRONT}"
    return reponse


def _refus():
    reponse = JsonResponse(
        {"detail": "accès refusé"},
        status=403,
        json_dumps_params={"ensure_ascii": False},
    )
    # no-store : un 403 ne doit pas non plus être rejoué au front.
    reponse["Cache-Control"] = "no-store"
    return _varier(reponse)


class FrontSecretMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not est_catalogue(request.path):
            return self.get_response(request)
        if not entete_accepte(request):
            return _refus()
        return _varier(self.get_response(request))
