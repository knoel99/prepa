"""Réglages Stripe lus dans Django. Le SDK n'est pas importé ici.

``STRIPE_MODE`` vaut ``test`` par défaut. En test, une clé ``sk_live_`` empêche
le démarrage ; en ``live``, une clé ``sk_test_`` l'empêche. Une clé vide laisse
le paiement fermé. Sans le jeu complet (secret de webhook et trois prix), les
boutons des tarifs ne s'activent pas.

La première demande qui a besoin de l'état de paiement lit chaque prix en HTTP
(``GET /v1/prices``) et compare ``livemode`` au mode. Seul un succès est gardé
dans le processus. Un échec est retenté au plus une fois par minute. Ce n'est
pas fait au démarrage.
"""

from __future__ import annotations

import json
import logging
import re
import threading
import time
import urllib.error
import urllib.request

from django.core.exceptions import ImproperlyConfigured

log = logging.getLogger(__name__)

FORFAITS_PAYANTS = ("pro", "max", "ultra")
# Codes d'avant le renommage (2026-11) : ils restent dans les métadonnées Stripe des
# abonnements et sessions créés avant, et peuvent arriver d'un front pas encore redéployé.
ANCIENS_CODES = {"max5": "max", "max20": "ultra"}
MODES = ("test", "live")

_ATTRIBUT_PRIX = {
    "pro": "STRIPE_PRICE_PRO",
    "max": "STRIPE_PRICE_MAX",
    "ultra": "STRIPE_PRICE_ULTRA",
}
_PREFIXE = {"test": "sk_test_", "live": "sk_live_"}
_ID_PRIX = re.compile(r"\Aprice_[A-Za-z0-9]+\Z")
_DELAI_PRIX_SECONDES = 3
_REPRISE_PRIX_SECONDES = 60
_URL_PRIX = "https://api.stripe.com/v1/prices/"
# Succès seulement. Les échecs sont dans ``_echec_prix`` (horodatage monotonic).
_cache_prix: set[tuple[str, str, str, str]] = set()
_echec_prix: dict[tuple[str, str, str, str], float] = {}
_verrou_prix = threading.Lock()


class _SansRedirection(urllib.request.HTTPRedirectHandler):
    """La clé ne suit pas une redirection."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ARG002
        return None


class _PrixIntrouvable(Exception):
    pass


class _PrixIllisible(Exception):
    pass


_ouvreur = urllib.request.build_opener(_SansRedirection)


def normaliser_forfait(valeur) -> str:
    """Code de forfait courant ; ``max5`` → ``max``, ``max20`` → ``ultra``."""
    texte = str(valeur or "").strip()
    return ANCIENS_CODES.get(texte, texte)


def verifier_cle(mode: str | None, cle: str | None) -> str:
    """Retourne ``test`` ou ``live``. Lève si le préfixe contredit le mode.

    Une clé vide est acceptée. Le message ne contient pas la clé, ni la valeur
    brute d'un mode illisible.
    """
    brut = (mode or "").strip().lower()
    if not brut:
        brut = "test"
    if brut not in MODES:
        raise ImproperlyConfigured("STRIPE_MODE doit valoir test ou live.")
    secret = (cle or "").strip()
    if brut == "test" and secret.startswith("sk_live_"):
        raise ImproperlyConfigured("STRIPE_MODE=test : une clé sk_live_ est refusée.")
    if brut == "live" and secret.startswith("sk_test_"):
        raise ImproperlyConfigured("STRIPE_MODE=live : une clé sk_test_ est refusée.")
    return brut


def journaliser_mode(mode: str) -> None:
    """Écrit le mode au journal. N'accepte que ``test`` ou ``live``."""
    if mode not in MODES:
        return
    log.info("Stripe : mode %s.", mode)


def _empreinte_prix() -> tuple[str, str, str, str] | None:
    from django.conf import settings

    mode = (getattr(settings, "STRIPE_MODE", "") or "test").strip().lower()
    if mode not in MODES:
        return None
    prix = tuple(prix_de(forfait) for forfait in FORFAITS_PAYANTS)
    if not all(prix):
        return None
    return (mode, *prix)


def _lire_prix(identifiant: str, cle: str) -> dict:
    """GET du prix. N'écrit ni la clé ni le corps dans une exception métier."""
    if not _ID_PRIX.fullmatch(identifiant):
        raise _PrixIntrouvable
    requete = urllib.request.Request(
        _URL_PRIX + identifiant,
        headers={
            "Authorization": f"Bearer {cle}",
            "Accept": "application/json",
            "User-Agent": "bellecopie",
        },
        method="GET",
    )
    try:
        with _ouvreur.open(requete, timeout=_DELAI_PRIX_SECONDES) as reponse:
            statut = int(getattr(reponse, "status", 200))
            brut = reponse.read(1 << 16)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise _PrixIntrouvable from exc
        raise _PrixIllisible from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise _PrixIllisible from exc
    if statut == 404:
        raise _PrixIntrouvable
    if statut >= 400:
        raise _PrixIllisible
    try:
        document = json.loads(brut.decode())
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise _PrixIllisible from exc
    if not isinstance(document, dict):
        raise _PrixIllisible
    return document


def _controler_prix(mode: str, cle: str) -> bool:
    """Faux si un prix manque ou n'a pas le ``livemode`` du mode. Jamais d'exception."""
    attendu = mode == "live"
    for forfait in FORFAITS_PAYANTS:
        variable = _ATTRIBUT_PRIX[forfait]
        try:
            document = _lire_prix(prix_de(forfait), cle)
        except _PrixIntrouvable:
            log.error("Stripe : %s est introuvable (mode %s).", variable, mode)
            return False
        except _PrixIllisible:
            log.error("Stripe : lecture de %s impossible (mode %s).", variable, mode)
            return False
        except Exception:
            log.error("Stripe : lecture de %s impossible (mode %s).", variable, mode)
            return False
        if document.get("livemode") is not attendu:
            log.error("Stripe : %s n'appartient pas au mode %s.", variable, mode)
            return False
    return True


def _prix_conformes() -> bool:
    """Succès mis en cache. Un échec n'est retenté qu'après une minute."""
    from django.conf import settings

    empreinte = _empreinte_prix()
    if empreinte is None:
        return False
    with _verrou_prix:
        if empreinte in _cache_prix:
            return True
        maintenant = time.monotonic()
        dernier = _echec_prix.get(empreinte)
        if dernier is not None and maintenant - dernier < _REPRISE_PRIX_SECONDES:
            return False
        mode = empreinte[0]
        cle = (settings.STRIPE_SECRET_KEY or "").strip()
        try:
            ok = _controler_prix(mode, cle)
        except Exception:
            log.error("Stripe : contrôle des prix impossible (mode %s).", mode)
            ok = False
        if ok:
            _cache_prix.add(empreinte)
            _echec_prix.pop(empreinte, None)
        else:
            _echec_prix[empreinte] = maintenant
        return ok


def paiement_ouvert() -> bool:
    """Vrai si la clé, le webhook et les prix du mode actif sont en place."""
    from django.conf import settings

    mode = (getattr(settings, "STRIPE_MODE", "") or "test").strip().lower()
    cle = (settings.STRIPE_SECRET_KEY or "").strip()
    prefixe = _PREFIXE.get(mode, "sk_test_")
    if not cle.startswith(prefixe):
        return False
    if not (settings.STRIPE_WEBHOOK_SECRET or "").strip():
        return False
    if not all(prix_de(forfait) for forfait in FORFAITS_PAYANTS):
        return False
    return _prix_conformes()


def prix_de(forfait: str) -> str:
    from django.conf import settings

    nom = _ATTRIBUT_PRIX.get(forfait)
    if not nom:
        return ""
    return (getattr(settings, nom, "") or "").strip()


def forfait_du_prix(price_id: str) -> str:
    """Identifiant interne du prix Stripe, ou une chaîne vide si inconnu."""
    identifiant = (price_id or "").strip()
    if not identifiant:
        return ""
    for forfait in FORFAITS_PAYANTS:
        if prix_de(forfait) == identifiant:
            return forfait
    return ""
