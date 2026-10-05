"""URLs racine du site de consultation La Belle Copie."""

from __future__ import annotations

import logging

from django.contrib import admin
from django.db import connection
from django.http import JsonResponse
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

log = logging.getLogger(__name__)


def healthz(_request):
    """Sonde de disponibilité pour Render.

    Un 200 sans requête signifie seulement que le process écoute. Render
    bascule alors le trafic, et le login (qui lit Postgres) échoue alors que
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
    path("admin/", admin.site.urls),
    path("healthz", healthz),
    # Avant le catalogue : même préfixe, donc même secret du front (middleware).
    path("api/catalog/discussions/", include("discussions.urls")),
    path("api/catalog/", include("catalog.urls")),
    path("api/auth/", include("comptes.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
]
