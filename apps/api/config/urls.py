"""URLs racine du site de consultation Sujets et corrigés.ai."""

from __future__ import annotations

import logging
import os

from django.conf import settings
from django.contrib import admin
from django.db import connection
from django.http import JsonResponse
from django.urls import include, path

log = logging.getLogger(__name__)


def healthz(_request):
    """Sonde de disponibilité pour Render.

    Un 200 sans requête signifie seulement que le process écoute. Render
    bascule alors le trafic, et le catalogue (qui lit Postgres) échoue alors que
    la sonde est déjà verte. ``SELECT 1`` refuse ce basculement tant que la
    base ne répond pas. Le message ne reprend pas l'erreur du moteur.
    """
    try:
        with connection.cursor() as curseur:
            curseur.execute("SELECT 1")
            curseur.fetchone()
    except Exception as exc:
        # Pas le message du moteur : il peut contenir l'hôte Postgres.
        log.warning("healthz : base indisponible (%s)", type(exc).__name__)
        connection.close()
        return JsonResponse({"status": "indisponible"}, status=503)
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("healthz", healthz),
    path("api/catalog/", include("catalog.urls")),
]
# L'hôte public de l'API est joignable : l'admin (édition des corrigés publiés) n'y est
# monté qu'en DEBUG ou sur demande explicite (DJANGO_ADMIN_ACTIF=1).
if settings.DEBUG or os.getenv("DJANGO_ADMIN_ACTIF") == "1":
    urlpatterns.insert(0, path("admin/", admin.site.urls))
