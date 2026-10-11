from django.urls import path

from . import stripe_vues, vues

urlpatterns = [
    path("inscription/", vues.InscriptionView.as_view(), name="auth-inscription"),
    path("fournisseurs/", vues.ConfigFournisseursView.as_view(), name="auth-fournisseurs"),
    path("google/", vues.GoogleView.as_view(), name="auth-google"),
    path("apple/", vues.AppleView.as_view(), name="auth-apple"),
    path("github/autoriser/", vues.GitHubAutoriserView.as_view(), name="auth-github-autoriser"),
    path("github/", vues.GitHubView.as_view(), name="auth-github"),
    path("openai/autoriser/", vues.OpenAIAutoriserView.as_view(), name="auth-openai-autoriser"),
    path("openai/", vues.OpenAIView.as_view(), name="auth-openai"),
    path("jeton/", vues.JetonView.as_view(), name="auth-jeton"),
    path("jeton/rafraichir/", vues.RafraichirView.as_view(), name="auth-rafraichir"),
    path("jeton/revoquer/", vues.RevoquerView.as_view(), name="auth-revoquer"),
    path("moi/", vues.MoiView.as_view(), name="auth-moi"),
    path("abonnement/", stripe_vues.AbonnementView.as_view(), name="auth-abonnement"),
    path(
        "abonnement/checkout/",
        stripe_vues.CheckoutView.as_view(),
        name="auth-abonnement-checkout",
    ),
    path(
        "abonnement/portail/",
        stripe_vues.PortailView.as_view(),
        name="auth-abonnement-portail",
    ),
    path(
        "verification-email/",
        vues.DemanderVerificationEmailView.as_view(),
        name="auth-verification-email",
    ),
    path(
        "verification-email/confirmer/",
        vues.ConfirmerEmailView.as_view(),
        name="auth-verification-email-confirmer",
    ),
    path("export/", vues.ExportView.as_view(), name="auth-export"),
    path("compte/", vues.SuppressionView.as_view(), name="auth-suppression"),
    path(
        "mot-de-passe/oublie/",
        vues.DemanderReinitialisationView.as_view(),
        name="auth-mot-de-passe-oublie",
    ),
    path(
        "mot-de-passe/reinitialiser/",
        vues.ReinitialiserMotDePasseView.as_view(),
        name="auth-mot-de-passe-reinitialiser",
    ),
    path("mot-de-passe/", vues.ChangerMotDePasseView.as_view(), name="auth-mot-de-passe"),
]
