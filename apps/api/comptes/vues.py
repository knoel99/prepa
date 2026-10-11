"""Vues d'identité. Le navigateur ne les appelle pas : le BFF Next, en interne."""

from __future__ import annotations

import logging
from contextlib import suppress

from config.limitation import (
    LectureAnonyme,
    MarquePortee,
    ParEmail,
    ParJeton,
    PlafondSite,
    verifier_plafonds,
)
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError as ErreurValidation
from django.utils import timezone
from rest_framework import status
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle, SimpleRateThrottle, UserRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView

from .abonnement import forfait_de, statut_de
from .config_fournisseurs import config_fournisseurs
from .courriel import envoyer_lien_confirmation, envoyer_lien_reinitialisation
from .domaines import DomaineRefuse
from .identite import (
    EmailFournisseurAbsent,
    FournisseurIndisponible,
    RattachementNonImplemente,
    VerificationFournisseurEchouee,
    emettre_jetons,
)
from .jeton_email import JetonInvalide, consommer_jeton, emettre_jeton
from .jeton_mdp import JetonInvalide as JetonMdpInvalide
from .jeton_mdp import appliquer as appliquer_reinitialisation
from .jeton_mdp import emettre_jeton as emettre_jeton_mdp
from .jeton_mdp import invalider_ouverts as invalider_jetons_mdp
from .models import JetonVerificationEmail, VerificationEmail
from .role import ROLE_ETUDIANT, ROLE_VERIFIE, role_de
from .serializers import (
    ChangementMotDePasseSerializer,
    DemandeReinitialisationSerializer,
    InscriptionSerializer,
    JetonSerializer,
    ReinitialisationSerializer,
)
from .verification import (
    terminer_apple,
    terminer_github,
    terminer_google,
    terminer_openai,
    url_autorisation_github,
    url_autorisation_openai,
)

log = logging.getLogger(__name__)
User = get_user_model()

# Même phrase que le compte existe ou non : la réponse ne sert pas d'oracle.
_DETAIL_REINITIALISATION = (
    "Si un compte avec mot de passe correspond à cette adresse, "
    "un lien de réinitialisation a été envoyé."
)

_ERREURS_FOURNISSEUR = (
    FournisseurIndisponible,
    VerificationFournisseurEchouee,
    EmailFournisseurAbsent,
    RattachementNonImplemente,
)

try:
    from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
except ImportError:  # pragma: no cover - l'app blacklist est installée en V1
    BlacklistedToken = None
    OutstandingToken = None


class PorteeAuth(MarquePortee, AnonRateThrottle):
    """Liens rares (confirmation, réinitialisation consommée), par IP du BFF."""

    scope = "auth"


class PorteeFournisseur(MarquePortee, AnonRateThrottle):
    """Échange avec un fournisseur. Toutes les requêtes viennent du BFF."""

    scope = "fournisseur"


class EssaisConnexion(ParEmail):
    """Échecs de connexion, par adresse. Un mot de passe juste ne compte pas.

    ``PorteeAuth`` compterait l'IP du BFF : un essai faux bloquerait les autres
    étudiants, et un attaquant partagerait leur budget.
    """

    scope = "connexion"

    def allow_request(self, request, view):
        view.essais_connexion = self
        return super().allow_request(request, view)

    def throttle_success(self):
        return True

    def noter_echec(self) -> None:
        if getattr(self, "key", None) is None:
            return
        SimpleRateThrottle.throttle_success(self)


class Inscriptions(ParEmail):
    """Créations de compte, par adresse e-mail."""

    scope = "inscription"


class DemandesReinitialisation(ParEmail):
    """Demandes de lien, par adresse. L'envoi réel ne concerne que les comptes."""

    scope = "reinitialisation"


class Rafraichissements(ParJeton):
    """Renouvellement, par empreinte du jeton. Chaque session a son budget."""

    scope = "rafraichissement"


class Revocations(ParJeton):
    scope = "revocation"


class AuthAnonyme(PlafondSite):
    """Plafond commun du site pour l'inscription, la connexion et le lien oublié."""

    scope = "auth_anonyme"


class ExportsCompte(MarquePortee, UserRateThrottle):
    """Export du compte, par identifiant. Le BFF partage une adresse."""

    scope = "export"


class VueInterne(APIView):
    """Hors DEBUG, l'URL publique (proxy Render, X-Forwarded-For) ne sert pas l'auth.

    Le BFF joint le réseau privé (sans cet en-tête) ou présente
    ``X-Bellecopie-Front`` (même secret que le catalogue) si un proxy
    a posé X-Forwarded-For — ex. API_ORIGIN encore sur l'URL publique.

    Pas de plafond par IP ici : le BFF présente toujours la même adresse.
    Chaque vue sensible choisit sa clé (adresse, jeton ou compte).
    """

    # JWTAuthentication fournit l'en-tête WWW-Authenticate : DRF laisse alors
    # les identifiants invalides en 401 (sinon il les rabat en 403).
    authentication_classes = [JWTAuthentication]
    permission_classes = [AllowAny]
    throttle_classes: list = []

    def initial(self, request, *args, **kwargs):
        if not settings.DEBUG and request.META.get("HTTP_X_FORWARDED_FOR"):
            from catalog.middleware import entete_accepte

            if not entete_accepte(request):
                raise PermissionDenied(
                    "L'authentification se fait via le site, pas sur l'URL publique de l'API."
                )
        super().initial(request, *args, **kwargs)


class InscriptionView(VueInterne):
    throttle_classes = [Inscriptions, AuthAnonyme]

    def check_throttles(self, request):
        verifier_plafonds(self, request, Inscriptions, AuthAnonyme)

    def post(self, request):
        serializer = InscriptionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({"id": user.pk, "role": role_de(user)}, status=status.HTTP_201_CREATED)


class JetonView(VueInterne):
    throttle_classes = [EssaisConnexion, AuthAnonyme]

    def check_throttles(self, request):
        verifier_plafonds(self, request, EssaisConnexion, AuthAnonyme)

    def post(self, request):
        serializer = JetonSerializer(data=request.data, context={"request": request})
        try:
            serializer.is_valid(raise_exception=True)
        except AuthenticationFailed:
            self.essais_connexion.noter_echec()
            raise
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class RafraichirView(VueInterne, TokenRefreshView):
    """Rotation + blacklist de l'ancien refresh (réglages SIMPLE_JWT)."""

    throttle_classes = [Rafraichissements]


class RevoquerView(VueInterne):
    throttle_classes = [Revocations]

    def post(self, request):
        brut = request.data.get("refresh")
        if brut:
            with suppress(TokenError):
                RefreshToken(brut).blacklist()
        return Response(status=status.HTTP_204_NO_CONTENT)


class _VueCompte(VueInterne):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    throttle_classes: list = []


class MoiView(_VueCompte):
    """Session lisible par le BFF : identifiant et rôle, pas l'e-mail."""

    def get(self, request):
        return Response({"id": request.user.pk, "role": role_de(request.user)})


class ExportView(_VueCompte):
    throttle_classes = [ExportsCompte]

    def get(self, request):
        user = request.user
        verification = VerificationEmail.objects.filter(user=user).first()
        confirmee = None
        if verification is not None and verification.email == (user.email or "").strip().lower():
            confirmee = verification.confirmee_le
        return Response(
            {
                "id": user.pk,
                "email": user.email,
                "role": role_de(user),
                "actif": user.is_active,
                "date_inscription": user.date_joined,
                "derniere_connexion": user.last_login,
                "email_confirmee_le": confirmee,
                "fournisseurs": sorted(
                    user.identites_externes.values_list("fournisseur", flat=True)
                ),
                "sujets_entrainement": _sujets_entrainement(user),
                "depots": _depots(user),
                "discussions": _discussions(user),
                "abonnement": {"forfait": forfait_de(user), "statut": statut_de(user)},
            }
        )


def _sujets_entrainement(user) -> list[dict]:
    """Export du compte : les sujets inédits lui appartiennent."""
    from entrainement.models import SujetInedit

    return [
        {
            "slug": sujet.slug,
            "concours": sujet.concours,
            "filiere": sujet.filiere,
            "matiere": sujet.matiere,
            "annee": sujet.annee,
            "theme": sujet.theme,
            "epreuve": sujet.epreuve,
            "mode": sujet.mode,
            "cree_le": sujet.cree_le,
            "contenu": sujet.contenu,
            "copie": sujet.copie,
            "notice": sujet.notice,
        }
        for sujet in SujetInedit.objects.filter(auteur=user)
    ]


# Borne du modèle Depot : un dépôt accepté tient dans l'export. Au-delà, extrait.
_CONTENU_DEPOT_EXPORT_MAX = 100_000
_EXTRAIT_DEPOT_EXPORT = 2_000


def _note_export(valeur):
    if valeur is None:
        return None
    return float(valeur)


def _depots(user) -> list[dict]:
    """Dépôts du compte courant. Pas de fichier hors base : le texte est `contenu`."""
    from depots.models import CONTENU_MAX, Depot

    plafond = min(_CONTENU_DEPOT_EXPORT_MAX, CONTENU_MAX)
    lignes = []
    for depot in Depot.objects.filter(auteur=user).order_by("cree_le", "id"):
        contenu = depot.contenu or ""
        complet = len(contenu) <= plafond
        ligne = {
            "id": depot.pk,
            "epreuve_slug": depot.epreuve_slug,
            "voie": depot.voie,
            "format_source": depot.format_source,
            "nom_fichier": depot.nom_fichier,
            "statut": depot.statut,
            "moteur": depot.moteur,
            "score_qualite_20": _note_export(depot.score_qualite_20),
            "note_jury_20": _note_export(depot.note_jury_20),
            "synthese": depot.synthese,
            "verdict": depot.verdict,
            "erreur": depot.erreur,
            "cree_le": depot.cree_le,
            "note_le": depot.note_le,
            "lien": f"/compte/depots/{depot.pk}",
            "contenu_complet": complet,
        }
        if complet:
            ligne["contenu"] = contenu
        else:
            ligne["contenu_longueur"] = len(contenu)
            ligne["contenu_extrait"] = contenu[:_EXTRAIT_DEPOT_EXPORT]
            ligne["reference"] = f"depot:{depot.pk}"
        lignes.append(ligne)
    return lignes


def _discussions(user) -> list[dict]:
    """Fils créés ou rejoints par le compte, et seulement ses messages."""
    from discussions.models import DiscussionMessage, DiscussionThread, blocs_liste

    ids = set(DiscussionThread.objects.filter(auteur=user).values_list("pk", flat=True))
    ids.update(DiscussionMessage.objects.filter(auteur=user).values_list("thread_id", flat=True))
    if not ids:
        return []
    fils = DiscussionThread.objects.filter(pk__in=ids).order_by("cree_a", "id")
    par_fil: dict[int, list] = {fil.pk: [] for fil in fils}
    messages = DiscussionMessage.objects.filter(auteur=user, thread_id__in=ids).order_by(
        "cree_a", "id"
    )
    for message in messages:
        par_fil[message.thread_id].append(
            {
                "id": message.pk,
                "auteur_id": message.auteur_id,
                "corps": message.corps,
                "cree_a": message.cree_a,
                "soft_deleted": message.soft_deleted,
            }
        )
    return [
        {
            "id": fil.pk,
            "epreuve_slug": fil.epreuve_slug,
            "titre": fil.titre,
            "ancre_question": fil.ancre_question,
            "blocs": blocs_liste(fil.blocs),
            "auteur_id": fil.auteur_id,
            "cree_a": fil.cree_a,
            "dernier_message_a": fil.dernier_message_a,
            "soft_deleted": fil.soft_deleted,
            "messages": par_fil[fil.pk],
        }
        for fil in fils
    ]


def _revoquer_tout(user) -> None:
    if OutstandingToken is None or BlacklistedToken is None:
        return
    for en_cours in OutstandingToken.objects.filter(user=user):
        BlacklistedToken.objects.get_or_create(token=en_cours)


class EssaisMotDePasseActuel(MarquePortee, UserRateThrottle):
    """Plafond des mots de passe actuels faux, par compte.

    `PorteeAuth` est un `AnonRateThrottle` : DRF ne l'applique pas à une
    requête déjà authentifiée, et le BFF présente toujours la même adresse.
    La clé est l'identifiant du compte. Le même budget couvre
    POST /api/auth/mot-de-passe/ et DELETE /api/auth/compte/. Le plafond
    n'est consommé que par `noter_echec`, appelé quand le mot de passe
    actuel est refusé — un changement réussi, une suppression réussie ou
    un compte sans mot de passe ne compte pas.
    """

    scope = "changement_mot_de_passe"

    def allow_request(self, request, view):
        view.essais_mot_de_passe = self
        return super().allow_request(request, view)

    def throttle_success(self):
        # `allow_request` enregistre d'habitude chaque passage. Ici, seul
        # un essai faux doit compter : la vue appelle `noter_echec`.
        return True

    def noter_echec(self) -> None:
        if getattr(self, "key", None) is None:
            return
        super().throttle_success()


class SuppressionView(_VueCompte):
    """Supprime le compte. Un mot de passe actuel faux compte dans le plafond partagé."""

    throttle_classes = [EssaisMotDePasseActuel]

    def delete(self, request):
        user = request.user
        if user.has_usable_password():
            mot_de_passe = request.data.get("password") or ""
            if not user.check_password(mot_de_passe):
                self.essais_mot_de_passe.noter_echec()
                return Response(
                    {"detail": "Mot de passe incorrect."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        elif request.data.get("confirmation") != "supprimer":
            return Response(
                {"detail": "Confirmez la suppression du compte."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        _revoquer_tout(user)
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


def _utilisateur_si_jeton(request):
    """Compte du Bearer s'il est valide. Un jeton absent ou illisible n'échoue pas."""
    entete = request.META.get("HTTP_AUTHORIZATION") or ""
    if not entete:
        return None
    try:
        couple = JWTAuthentication().authenticate(request)
    except Exception:
        return None
    if couple is None:
        return None
    user, _jeton = couple
    return user if user.is_active else None


class DemandesVerificationEmail(MarquePortee, UserRateThrottle):
    """Plafond des demandes de lien de confirmation, par compte.

    `PorteeAuth` est un `AnonRateThrottle` : DRF ne l'applique pas à une
    requête déjà authentifiée (`get_cache_key` renvoie `None`), et le BFF
    présente toujours la même adresse. Chaque POST authentifié qui atteint
    la vue consomme le quota — envoi réussi, échec SMTP, ou retour sans
    message (adresse déjà confirmée, adresse absente, domaine refusé).
    """

    scope = "verification_email"


class DemanderVerificationEmailView(_VueCompte):
    """Envoie le lien. Un domaine hors liste est refusé, sans e-mail."""

    throttle_classes = [DemandesVerificationEmail]

    def post(self, request):
        user = request.user
        email = (user.email or "").strip().lower()
        if not email:
            return Response(
                {"detail": "Ce compte n'a pas d'adresse à confirmer.", "code": "email_absent"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        if role_de(user) == ROLE_VERIFIE:
            return Response(
                {"detail": "Cette adresse est déjà confirmée.", "role": ROLE_VERIFIE},
                status=status.HTTP_200_OK,
            )
        try:
            jeton = emettre_jeton(user)
        except DomaineRefuse as exc:
            return Response(
                {"detail": str(exc), "code": "domaine_refuse"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            envoyer_lien_confirmation(user, jeton)
        except Exception:
            log.exception("Envoi du lien de confirmation impossible.")
            JetonVerificationEmail.objects.filter(user=user, utilise_le__isnull=True).update(
                utilise_le=timezone.now()
            )
            return Response(
                {
                    "detail": "L'envoi du lien a échoué. Réessayez plus tard.",
                    "code": "envoi_echoue",
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        return Response(
            {
                "detail": "Un lien de confirmation a été envoyé à votre adresse.",
                "role": ROLE_ETUDIANT,
            },
            status=status.HTTP_200_OK,
        )


class ConfirmerEmailView(VueInterne):
    """Le clic sur le lien : le jeton est la preuve, le compte n'a pas à être ouvert."""

    throttle_classes = [PorteeAuth]

    def post(self, request):
        try:
            user = consommer_jeton(request.data.get("jeton"))
        except DomaineRefuse as exc:
            return Response(
                {"detail": str(exc), "code": "domaine_refuse"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except JetonInvalide:
            return Response(
                {
                    "detail": (
                        "Ce lien de confirmation n'est plus valable. "
                        "Demandez-en un nouveau depuis votre compte."
                    ),
                    "code": "jeton_invalide",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        corps = {"id": user.pk, "role": role_de(user)}
        if _utilisateur_si_jeton(request) is not None and request.user.pk == user.pk:
            emis = emettre_jetons(user)
            corps["access"] = emis["access"]
            corps["refresh"] = emis["refresh"]
            corps["mot_de_passe"] = emis["mot_de_passe"]
        return Response(corps, status=status.HTTP_200_OK)


class DemanderReinitialisationView(VueInterne):
    """E-mail → lien, seulement si le compte a un mot de passe.

    Le plafond est par adresse : le BFF ne distingue pas les clients.

    L'absence de compte, un compte inactif ou un compte sans mot de passe
    reçoivent la même réponse. Un échec SMTP, lui, n'est pas maquillé en succès.
    """

    throttle_classes = [DemandesReinitialisation, AuthAnonyme]

    def check_throttles(self, request):
        verifier_plafonds(self, request, DemandesReinitialisation, AuthAnonyme)

    def post(self, request):
        serializer = DemandeReinitialisationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]
        user = User.objects.filter(email__iexact=email, is_active=True).first()
        if user is not None and user.has_usable_password():
            jeton = emettre_jeton_mdp(user)
            try:
                envoyer_lien_reinitialisation(user, jeton)
            except Exception:
                log.exception("Envoi du lien de réinitialisation impossible.")
                invalider_jetons_mdp(user)
                return Response(
                    {
                        "detail": "L'envoi du lien a échoué. Réessayez plus tard.",
                        "code": "envoi_echoue",
                    },
                    status=status.HTTP_503_SERVICE_UNAVAILABLE,
                )
        return Response({"detail": _DETAIL_REINITIALISATION}, status=status.HTTP_200_OK)


class ReinitialiserMotDePasseView(VueInterne):
    """Consomme le lien et révoque les jetons de renouvellement encore ouverts."""

    throttle_classes = [PorteeAuth]

    def post(self, request):
        serializer = ReinitialisationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            user = appliquer_reinitialisation(
                serializer.validated_data["jeton"],
                serializer.validated_data["password"],
            )
        except ErreurValidation as exc:
            return Response({"password": list(exc.messages)}, status=status.HTTP_400_BAD_REQUEST)
        except JetonMdpInvalide:
            return Response(
                {
                    "detail": (
                        "Ce lien de réinitialisation n'est plus valable. Demandez-en un nouveau."
                    ),
                    "code": "jeton_invalide",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        _revoquer_tout(user)
        return Response(
            {"detail": "Mot de passe mis à jour.", "id": user.pk},
            status=status.HTTP_200_OK,
        )


class ChangerMotDePasseView(_VueCompte):
    """Mot de passe actuel exigé. Un compte de fournisseur, sans mot de passe, est refusé."""

    throttle_classes = [EssaisMotDePasseActuel]

    def post(self, request):
        user = request.user
        if not user.has_usable_password():
            return Response(
                {
                    "detail": (
                        "Ce compte n'a pas de mot de passe : il est ouvert par un fournisseur."
                    ),
                    "code": "sans_mot_de_passe",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        ancien = request.data.get("password")
        if not isinstance(ancien, str) or not user.check_password(ancien):
            self.essais_mot_de_passe.noter_echec()
            return Response(
                {"detail": "Mot de passe actuel incorrect."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        serializer = ChangementMotDePasseSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user.set_password(serializer.validated_data["nouveau"])
        user.save(update_fields=["password"])
        _revoquer_tout(user)
        emis = emettre_jetons(user)
        return Response(
            {
                "detail": "Mot de passe mis à jour.",
                "access": emis["access"],
                "refresh": emis["refresh"],
                "mot_de_passe": True,
            },
            status=status.HTTP_200_OK,
        )


def _erreur_fournisseur(exc: Exception) -> Response:
    if isinstance(exc, FournisseurIndisponible):
        return Response(
            {
                "detail": "Ce fournisseur n'est pas configuré.",
                "code": "fournisseur_absent",
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    if isinstance(exc, RattachementNonImplemente):
        return Response(
            {
                "detail": (
                    "Un compte existe déjà avec cette adresse. Le rattachement d'un "
                    "fournisseur à un compte existant n'est pas implémenté."
                ),
                "code": "rattachement_non_implemente",
            },
            status=status.HTTP_409_CONFLICT,
        )
    if isinstance(exc, EmailFournisseurAbsent):
        return Response(
            {
                "detail": (
                    "Le fournisseur n'a pas transmis d'e-mail utilisable. "
                    "Aucun compte n'est créé, et aucun rattachement n'est tenté."
                ),
                "code": "email_absent",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    if isinstance(exc, VerificationFournisseurEchouee):
        return Response(
            {
                "detail": "La connexion avec ce fournisseur a échoué.",
                "code": "verification",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
    raise exc


class ConfigFournisseursView(VueInterne):
    """Quels boutons afficher. Jamais de secret dans cette réponse."""

    throttle_classes = [LectureAnonyme]

    def get(self, request):
        cfg = config_fournisseurs()
        return Response(
            {
                "google": {"client_id": cfg.google_client_id} if cfg.google_pret else None,
                "apple": {"client_id": cfg.apple_client_id} if cfg.apple_pret else None,
                "github": cfg.github_pret,
                "openai": cfg.openai_pret,
            }
        )


class _VueCode(VueInterne):
    throttle_classes = [PorteeFournisseur]

    def _repondre(self, exc: Exception) -> Response:
        return _erreur_fournisseur(exc)


class GoogleView(_VueCode):
    def post(self, request):
        try:
            user = terminer_google(request.data.get("credential") or "")
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class AppleView(_VueCode):
    def post(self, request):
        try:
            user = terminer_apple(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("nonce") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class GitHubAutoriserView(_VueCode):
    def post(self, request):
        try:
            url = url_autorisation_github(
                request.data.get("state") or "",
                request.data.get("code_challenge") or "",
                request.data.get("redirect_uri") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response({"url": url})


class GitHubView(_VueCode):
    def post(self, request):
        try:
            user = terminer_github(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("code_verifier") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))


class OpenAIAutoriserView(_VueCode):
    def post(self, request):
        try:
            url = url_autorisation_openai(
                request.data.get("state") or "",
                request.data.get("code_challenge") or "",
                request.data.get("nonce") or "",
                request.data.get("redirect_uri") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response({"url": url})


class OpenAIView(_VueCode):
    def post(self, request):
        try:
            user = terminer_openai(
                request.data.get("code") or "",
                request.data.get("redirect_uri") or "",
                request.data.get("code_verifier") or "",
                request.data.get("nonce") or "",
            )
        except _ERREURS_FOURNISSEUR as exc:
            return self._repondre(exc)
        return Response(emettre_jetons(user))
