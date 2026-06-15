"""URLs racine du SaaS prepa."""

from __future__ import annotations

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def healthz(_request):
    """Sonde de santé pour Render."""
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz", healthz),
    path("api/auth/", include("accounts.urls")),
    path("api/catalogue/", include("catalogue.urls")),
    path("api/billing/", include("billing.urls")),
    path("api/tutor/", include("tutor.urls")),
]
