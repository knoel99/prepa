"""URLs racine du site de consultation La Belle Copie."""

from __future__ import annotations

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


def healthz(_request):
    """Sonde de santé pour Render."""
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
