"""Aligne les appels du réseau privé Render sur l'hôte public déjà autorisé."""

from __future__ import annotations

import os

from django.conf import settings


class ReseauPriveMiddleware:
    """Le serveur Next parle HTTP au nom interne. Ce nom n'est pas dans ALLOWED_HOSTS.

    Le proxy public pose X-Forwarded-For. Une requête sans cet en-tête vient du
    réseau privé : on présente l'hôte public (RENDER_EXTERNAL_HOSTNAME) et on
    indique un proto https pour ne pas rediriger le trafic interne vers l'URL publique.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not settings.DEBUG and not request.META.get("HTTP_X_FORWARDED_FOR"):
            public = (os.getenv("RENDER_EXTERNAL_HOSTNAME") or "").strip()
            if public:
                request.META["HTTP_HOST"] = public
            request.META["HTTP_X_FORWARDED_PROTO"] = "https"
        return self.get_response(request)
