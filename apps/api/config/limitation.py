"""Plafonds de débit de la lecture du catalogue (throttling DRF, cache du process).

Django ne voit que l'IP du serveur Next : le proxy Next retire ``X-Forwarded-For``
et joint l'adresse du visiteur dans ``X-Bellecopie-Client``, derrière le secret du
front qu'un navigateur ne peut pas présenter. Une clé par IP compterait donc tout le
site ensemble. Les appels du serveur Next lui-même (rendu serveur, MCP), sans adresse
jointe, partagent un plafond plus haut. Le 429 garde le message de DRF et Retry-After.
"""

from __future__ import annotations

import math
from functools import wraps

from django.http import JsonResponse
from rest_framework.exceptions import Throttled
from rest_framework.throttling import AnonRateThrottle


def _client(request) -> str:
    """Adresse du visiteur jointe par le proxy Next, ou chaîne vide."""
    client = (request.META.get("HTTP_X_BELLECOPIE_CLIENT") or "").strip()
    return client if len(client) <= 64 and client.isprintable() else ""


class LectureVisiteur(AnonRateThrottle):
    """Portée ``anon`` (``API_THROTTLE_ANON``) : un compteur par visiteur."""

    scope = "anon"

    def get_cache_key(self, request, view):
        client = _client(request)
        if not client:
            return None
        return self.cache_format % {"scope": self.scope, "ident": f"client:{client}"}


class LectureServeur(AnonRateThrottle):
    """Portée ``anon_serveur`` : un compteur commun aux appels du serveur Next."""

    scope = "anon_serveur"

    def get_cache_key(self, request, view):
        if _client(request):
            return None
        return self.cache_format % {"scope": self.scope, "ident": "serveur"}


def limiter_lecture(vue):
    """Mêmes plafonds pour les vues fonction (Markdown, PDF, SVG).

    Une vue DRF répondrait 406 à ``Accept: text/markdown`` ou ``image/svg+xml``.
    """

    @wraps(vue)
    def enveloppe(request, *args, **kwargs):
        for classe in (LectureVisiteur, LectureServeur):
            limite = classe()
            if limite.allow_request(request, None):
                continue
            attente = limite.wait()
            reponse = JsonResponse(
                {"detail": str(Throttled(attente).detail)},
                status=429,
                json_dumps_params={"ensure_ascii": False},
            )
            reponse["Cache-Control"] = "no-store"
            if attente:
                reponse["Retry-After"] = str(math.ceil(attente))
            return reponse
        return vue(request, *args, **kwargs)

    return enveloppe
