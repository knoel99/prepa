"""Plafonds de débit et réponse 429.

Le cache Django (mémoire du process, pas un service payant) garde l'historique.
Le BFF Next retire ``X-Forwarded-For`` : une clé par adresse IP compterait tout
le site ensemble. Les gestes anonymes sensibles sont donc comptés sur l'e-mail ou
l'empreinte du jeton. La lecture du catalogue est comptée par visiteur : le proxy
Next joint son adresse (``X-Bellecopie-Client``) au secret front, qu'un navigateur
ne peut pas présenter. Les appels du serveur Next lui-même (rendu serveur, MCP,
balise), sans adresse jointe, partagent un plafond large (``anon_serveur``).
"""

from __future__ import annotations

import hashlib
import math
from functools import wraps

from django.http import JsonResponse
from rest_framework.exceptions import APIException, Throttled
from rest_framework.throttling import AnonRateThrottle, SimpleRateThrottle

MESSAGE_DEFAUT = "Trop de requêtes. Réessayez dans un instant."

MESSAGES = {
    "anon": "Trop de consultations. Réessayez dans un instant.",
    "anon_serveur": "Trop de consultations. Réessayez dans un instant.",
    "auth": "Trop de tentatives. Réessayez dans un instant.",
    "connexion": "Trop de tentatives de connexion. Réessayez dans un instant.",
    "inscription": "Trop d'inscriptions pour cette adresse. Réessayez dans un instant.",
    "reinitialisation": "Trop de demandes de réinitialisation. Réessayez dans un instant.",
    "auth_anonyme": "Trop de tentatives. Réessayez dans un instant.",
    "rafraichissement": "Trop de renouvellements de session. Réessayez dans un instant.",
    "revocation": "Trop de révocations. Réessayez dans un instant.",
    "fournisseur": "Trop de tentatives de connexion. Réessayez dans un instant.",
    "export": "Trop d'exports. Réessayez dans un instant.",
    "changement_mot_de_passe": "Trop de tentatives. Réessayez dans une minute.",
    "verification_email": "Trop de demandes de confirmation. Réessayez dans une minute.",
    "discussion": "Trop d'écritures d'affilée : réessayez dans une minute.",
    "validation": "Trop de validations. Réessayez dans un instant.",
}


def message_pour(portee: str) -> str:
    return MESSAGES.get(portee) or MESSAGE_DEFAUT


def gestionnaire_exceptions(exc, context):
    """Remplace le texte DRF (« Requête ralentie ») par une phrase française.

    L'en-tête ``Retry-After`` est déjà posé par DRF quand l'attente est connue.
    """
    from rest_framework.views import exception_handler

    reponse = exception_handler(exc, context)
    if reponse is None or not isinstance(exc, Throttled):
        return reponse
    if isinstance(reponse.data, dict) and "detail" in reponse.data:
        request = context.get("request") if context else None
        portee = getattr(request, "limite_portee", "") if request is not None else ""
        reponse.data["detail"] = message_pour(str(portee or ""))
    return reponse


class MarquePortee:
    """Mémorise la portée refusée pour le message français."""

    def allow_request(self, request, view):
        autorise = super().allow_request(request, view)
        if not autorise:
            request.limite_portee = self.scope
        return autorise


_META_CLIENT = "HTTP_X_BELLECOPIE_CLIENT"


class LectureAnonyme(MarquePortee, AnonRateThrottle):
    """Lecture anonyme, portée ``anon`` (``API_THROTTLE_ANON``), par visiteur.

    Avec le secret front : l'adresse jointe par le proxy Next, sinon (appel du serveur
    Next) un compteur commun ``anon_serveur``. Sans secret : l'adresse vue par Django.
    """

    def get_cache_key(self, request, view):
        from catalog.middleware import entete_accepte

        if not entete_accepte(request):
            return super().get_cache_key(request, view)
        client = (request.META.get(_META_CLIENT) or "").strip()
        if client and len(client) <= 64 and client.isprintable():
            return self.cache_format % {"scope": self.scope, "ident": f"client:{client}"}
        # Appel du serveur Next : son propre plafond, plus haut, partagé.
        self.scope = "anon_serveur"
        self.rate = self.get_rate()
        self.num_requests, self.duration = self.parse_rate(self.rate)
        return self.cache_format % {"scope": self.scope, "ident": "serveur"}


def _corps(request) -> dict:
    """Corps déjà parsé. Un corps illisible ne doit pas lever dans le plafond."""
    try:
        donnees = request.data
    except (APIException, AttributeError, ValueError):
        return {}
    if isinstance(donnees, dict):
        return donnees
    return {}


def identifiant_email(request) -> str:
    """Adresse normalisée, ou ``absent`` si le corps n'en porte pas une."""
    brut = _corps(request).get("email")
    if not isinstance(brut, str):
        return "absent"
    email = brut.strip().lower()
    if not email or "@" not in email or len(email) > 254 or any(c in email for c in "\r\n\x00"):
        return "absent"
    return email


def identifiant_jeton(request, champ: str) -> str:
    """Empreinte du jeton. La valeur en clair ne reste pas dans la clé de cache."""
    brut = _corps(request).get(champ)
    if not isinstance(brut, str):
        return "absent"
    brut = brut.strip()
    if not brut or len(brut) > 8192:
        return "absent"
    return hashlib.sha256(brut.encode()).hexdigest()


class ParEmail(MarquePortee, SimpleRateThrottle):
    """Compte sur l'adresse du corps, pas sur l'IP du BFF."""

    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": identifiant_email(request)}


class PlafondSite(MarquePortee, SimpleRateThrottle):
    """Un seul compteur pour le site.

    Le BFF ne sépare pas les clients. Ce plafond arrête un flot d'adresses
    différentes ; il reste haut pour qu'une classe puisse se connecter.
    """

    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": "site"}


def verifier_plafonds(vue, request, *classes) -> None:
    """Applique les plafonds dans l'ordre et s'arrête au premier refus.

    DRF interroge toutes les classes même après un refus : le plafond du site
    compterait alors les essais déjà bloqués par adresse, et un seul compte
    finirait par fermer la connexion pour tout le monde.
    """
    for classe in classes:
        limite = classe()
        if not limite.allow_request(request, vue):
            vue.throttled(request, limite.wait())


class ParJeton(MarquePortee, SimpleRateThrottle):
    """Compte sur l'empreinte d'un jeton du corps."""

    champ = "refresh"

    def get_cache_key(self, request, view):
        return self.cache_format % {
            "scope": self.scope,
            "ident": identifiant_jeton(request, self.champ),
        }


def _reponse_limite(limite: SimpleRateThrottle) -> JsonResponse:
    attente = limite.wait()
    reponse = JsonResponse(
        {"detail": message_pour(getattr(limite, "scope", ""))},
        status=429,
        json_dumps_params={"ensure_ascii": False},
    )
    reponse["Cache-Control"] = "no-store"
    if attente:
        reponse["Retry-After"] = str(math.ceil(attente))
    return reponse


def limiter_lecture(vue):
    """Même plafond ``anon`` que les vues DRF du catalogue, pour les vues fonction."""

    @wraps(vue)
    def enveloppe(request, *args, **kwargs):
        limite = LectureAnonyme()
        if not limite.allow_request(request, None):
            return _reponse_limite(limite)
        return vue(request, *args, **kwargs)

    return enveloppe
