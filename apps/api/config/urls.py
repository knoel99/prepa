"""URLs racine du site de consultation Sujets et corrigés.ai."""

from __future__ import annotations

import logging

from comptes.stripe_vues import disponibilite, webhook_stripe
from django.conf import settings
from django.contrib import admin
from django.db import connection
from django.http import Http404, JsonResponse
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


class _ReserveAuDebug:
    """Hors DEBUG, le document n'est pas servi.

    Le schéma liste des routes que le secret du front ferme déjà
    (rédactions IA, authentification). En développement, le comportement
    reste celui de drf-spectacular.
    """

    def dispatch(self, request, *args, **kwargs):
        if not settings.DEBUG:
            raise Http404
        return super().dispatch(request, *args, **kwargs)


class SchemaSiDebug(_ReserveAuDebug, SpectacularAPIView):
    """Schéma OpenAPI, seulement si DEBUG."""


class DocsSiDebug(_ReserveAuDebug, SpectacularSwaggerView):
    """Swagger UI, seulement si DEBUG."""


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz", healthz),
    # Avant le catalogue : même préfixe, donc même secret du front (middleware).
    path("api/catalog/discussions/", include("discussions.urls")),
    path("api/catalog/entrainement/", include("entrainement.urls")),
    path("api/catalog/ia/", include("ia_gratuite.urls")),
    path("api/catalog/depots/", include("depots.urls")),
    path("api/catalog/", include("catalog.urls")),
    path("api/auth/", include("comptes.urls")),
    # Hors /api/auth/ : Stripe appelle l'API en public, sans jeton ni secret de front.
    # Hors /api/catalog/ : le middleware du front ne s'applique pas.
    path("api/stripe/disponibilite/", disponibilite, name="stripe-disponibilite"),
    path("api/stripe/webhook/", webhook_stripe, name="stripe-webhook"),
    path("api/schema/", SchemaSiDebug.as_view(), name="schema"),
    path("api/docs/", DocsSiDebug.as_view(url_name="schema"), name="swagger-ui"),
]
