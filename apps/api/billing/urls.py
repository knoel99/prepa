from __future__ import annotations

from django.urls import path

from .views import CheckoutView, MonPlanView, OffreListView, webhook

app_name = "billing"

urlpatterns = [
    path("offres/", OffreListView.as_view(), name="offre-list"),
    path("mon-plan/", MonPlanView.as_view(), name="mon-plan"),
    path("checkout/", CheckoutView.as_view(), name="checkout"),
    path("webhook/", webhook, name="webhook"),
]
