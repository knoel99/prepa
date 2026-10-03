from django.urls import path

from . import vues

urlpatterns = [
    path("inscription/", vues.InscriptionView.as_view(), name="auth-inscription"),
    path("jeton/", vues.JetonView.as_view(), name="auth-jeton"),
    path("jeton/rafraichir/", vues.RafraichirView.as_view(), name="auth-rafraichir"),
    path("jeton/revoquer/", vues.RevoquerView.as_view(), name="auth-revoquer"),
    path("moi/", vues.MoiView.as_view(), name="auth-moi"),
    path("export/", vues.ExportView.as_view(), name="auth-export"),
    path("compte/", vues.SuppressionView.as_view(), name="auth-suppression"),
]
