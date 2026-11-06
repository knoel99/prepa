"""Client HTTP vers OpenRouter, sans SDK.

Une seule clé, ``OPENROUTER_API_KEY`` (environnement, sinon le ``.env`` de la
racine), sert tous les forfaits. Le forfait du compte choisit le modèle :

- ``BELLECOPIE_OPENROUTER_MODELE`` pour ``gratuit`` (suffixe ``:free`` obligatoire) ;
- ``BELLECOPIE_OPENROUTER_MODELE_PRO``, ``_MAX`` et ``_ULTRA`` pour les forfaits
  payants. Une variable vide laisse ce forfait sur le modèle ``:free`` du gratuit :
  aucun identifiant payant n'est écrit dans le code.

Sur 429, ou sur une erreur d'un modèle qui n'est pas ``:free``, le secours
``BELLECOPIE_OPENROUTER_MODELE_SECOURS`` est essayé une fois. L'échec reste une
erreur montrable. Le corps lu est borné : la réponse ne peut pas gonfler le process.
"""

from __future__ import annotations

import json
import logging
import os
import re
import urllib.error
import urllib.request
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from django.conf import settings

log = logging.getLogger(__name__)

URL_DEFAUT = "https://openrouter.ai/api/v1/chat/completions"
MODELE_DEFAUT = "google/gemma-4-31b-it:free"
MODELE_SECOURS_DEFAUT = "nvidia/nemotron-3-super-120b-a12b:free"
_SUFFIXE = ":free"
_DELAI_SECONDES = 20
# Au-delà, on abandonne : un modèle gratuit ne doit pas remplir la RAM.
_PLAFOND_REPONSE = 64 * 1024
_JETONS_DEFAUT = 1200
_FORFAIT_GRATUIT = "gratuit"
_FORFAITS = (_FORFAIT_GRATUIT, "pro", "max", "ultra")
# Un seul endroit : forfait payant → variable d'environnement.
_REGLAGES_PAYANTS = {
    "pro": "BELLECOPIE_OPENROUTER_MODELE_PRO",
    "max": "BELLECOPIE_OPENROUTER_MODELE_MAX",
    "ultra": "BELLECOPIE_OPENROUTER_MODELE_ULTRA",
}
# Anciens noms (forfaits « max5 » / « max20 ») lus en repli si le nouveau est vide.
_ANCIENS_REGLAGES = {
    "max": "BELLECOPIE_OPENROUTER_MODELE_MAX5",
    "ultra": "BELLECOPIE_OPENROUTER_MODELE_MAX20",
}
# fournisseur/modèle, suffixe facultatif. Pas d'espace, pas d'URL.
_IDENTIFIANT = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,64}/[A-Za-z0-9][A-Za-z0-9._:-]{0,120}$")


class IaGratuiteErreur(Exception):
    """Erreur montrable à l'élève. ``statut`` est le code HTTP de la vue."""

    statut = 503


class CleAbsente(IaGratuiteErreur):
    """``OPENROUTER_API_KEY`` est vide : la fonction reste éteinte."""


class ModeleRefuse(IaGratuiteErreur):
    """Identifiant sans suffixe ``:free``, ou modèle de secours identique mal formé."""


class QuotaGratuit(IaGratuiteErreur):
    """Les modèles gratuits ont répondu 429."""

    statut = 429


class AppelInterrompu(IaGratuiteErreur):
    """Délai, HTTP autre que 429, ou corps inutilisable. Jamais un 500."""


class _QuotaInterne(Exception):
    """429 d'un seul modèle. N'atteint pas la vue."""


@dataclass(frozen=True)
class ReponseGratuite:
    texte: str
    modele: str


@lru_cache(maxsize=1)
def _dotenv() -> dict[str, str | None]:
    try:
        from dotenv import dotenv_values
    except ImportError:
        return {}
    chemin = Path(settings.BASE_DIR).parent.parent / ".env"
    if not chemin.is_file():
        return {}
    return dict(dotenv_values(chemin))


def reglage(nom: str) -> str:
    """Environnement d'abord, y compris une valeur vide. Le ``.env`` ne l'écrase pas."""
    if nom in os.environ:
        return os.environ[nom].strip()
    brut = _dotenv().get(nom)
    return brut.strip() if isinstance(brut, str) else ""


def modele_gratuit(identifiant: str) -> str:
    """Construit un identifiant appelable. Tout le reste est refusé."""
    propre = identifiant.strip()
    if not propre.endswith(_SUFFIXE):
        raise ModeleRefuse(
            "Modèle refusé : seul un identifiant OpenRouter terminé par :free est accepté."
        )
    base = propre[: -len(_SUFFIXE)]
    if (
        not base
        or "/" not in base
        or base.startswith("/")
        or base.endswith("/")
        or ":" in base
        or any(caractere.isspace() for caractere in propre)
    ):
        raise ModeleRefuse(
            "Modèle refusé : seul un identifiant OpenRouter terminé par :free est accepté."
        )
    return propre


def _modele_ouvert(identifiant: str) -> str:
    """Identifiant payant. La valeur refusée n'est pas recopiée : elle peut être n'importe quoi."""
    propre = identifiant.strip()
    if not _IDENTIFIANT.fullmatch(propre) or propre.endswith(_SUFFIXE):
        raise ModeleRefuse("Modèle refusé : l'identifiant OpenRouter du forfait est invalide.")
    return propre


def modele_secours() -> str:
    """Secours ``:free``. Validé même si l'appel n'aura pas à s'en servir."""
    return modele_gratuit(reglage("BELLECOPIE_OPENROUTER_MODELE_SECOURS") or MODELE_SECOURS_DEFAUT)


def _modele_gratuit_regle() -> str:
    return modele_gratuit(reglage("BELLECOPIE_OPENROUTER_MODELE") or MODELE_DEFAUT)


def modeles() -> tuple[str, str]:
    """Paire (principal gratuit, secours). Les deux sont validés, même si la clé manque."""
    return _modele_gratuit_regle(), modele_secours()


def modele_du_forfait(forfait: str) -> str:
    """Modèle du forfait. Payant non réglé, ou forfait inconnu : le ``:free`` du gratuit.

    Un compte gratuit ne lit pas les variables des forfaits payants.
    """
    if forfait in _REGLAGES_PAYANTS:
        brut = reglage(_REGLAGES_PAYANTS[forfait])
        if not brut and forfait in _ANCIENS_REGLAGES:
            brut = reglage(_ANCIENS_REGLAGES[forfait])
        if brut:
            if brut.endswith(_SUFFIXE):
                return modele_gratuit(brut)
            return _modele_ouvert(brut)
    return _modele_gratuit_regle()


def forfait_du_compte(compte: str) -> str:
    """Forfait enregistré. Absent, illisible ou hors grille : gratuit."""
    identifiant = str(compte).strip()
    if not identifiant.isdigit():
        return _FORFAIT_GRATUIT
    from comptes.abonnement import forfait_de
    from django.contrib.auth import get_user_model

    user = get_user_model().objects.filter(pk=int(identifiant)).first()
    if user is None:
        return _FORFAIT_GRATUIT
    forfait = forfait_de(user)
    if forfait not in _FORFAITS:
        return _FORFAIT_GRATUIT
    return forfait


def disponible() -> bool:
    """Vrai seulement si la clé est posée et les deux identifiants sont ``:free``."""
    if not reglage("OPENROUTER_API_KEY"):
        return False
    try:
        modeles()
    except ModeleRefuse:
        return False
    return True


def url_completion() -> str:
    """URL d'appel. L'officielle, ou une boucle locale pour un simulateur."""
    brut = reglage("BELLECOPIE_OPENROUTER_URL")
    if not brut:
        return URL_DEFAUT
    morceaux = urlsplit(brut)
    if (
        morceaux.scheme not in {"http", "https"}
        or morceaux.hostname not in {"127.0.0.1", "localhost"}
        or morceaux.username
        or morceaux.password
    ):
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    return brut


def _http_reel(url: str, corps: bytes, cle: str, delai: float) -> tuple[int, bytes]:
    requete = urllib.request.Request(
        url,
        data=corps,
        headers={
            "Authorization": f"Bearer {cle}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "bellecopie",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(requete, timeout=delai) as reponse:
            return int(getattr(reponse, "status", 200)), reponse.read(_PLAFOND_REPONSE + 1)
    except urllib.error.HTTPError as exc:
        try:
            brut = exc.read(_PLAFOND_REPONSE + 1)
        except OSError:
            brut = b""
        return int(exc.code), brut
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.") from exc


def _envoyer(url: str, corps: bytes, cle: str) -> tuple[int, bytes]:
    injecte = getattr(settings, "IA_GRATUITE_HTTP", None)
    if injecte is not None:
        return injecte(url, corps, _DELAI_SECONDES)
    return _http_reel(url, corps, cle, _DELAI_SECONDES)


def _texte_choix(document: object) -> str:
    if not isinstance(document, dict):
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    choix = document.get("choices")
    if not isinstance(choix, list) or not choix or not isinstance(choix[0], dict):
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    message = choix[0].get("message")
    if not isinstance(message, dict):
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    contenu = message.get("content")
    if isinstance(contenu, str) and contenu.strip():
        return contenu.strip()
    if isinstance(contenu, list):
        morceaux = [
            part["text"]
            for part in contenu
            if isinstance(part, dict) and isinstance(part.get("text"), str)
        ]
        texte = "\n".join(morceaux).strip()
        if texte:
            return texte
    raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")


def _un_appel(
    cle: str, modele: str, *, url: str, systeme: str, utilisateur: str, jetons: int
) -> tuple[str, dict]:
    corps = json.dumps(
        {
            "model": modele,
            "messages": [
                {"role": "system", "content": systeme},
                {"role": "user", "content": utilisateur},
            ],
            "max_tokens": jetons,
            "temperature": 0.4,
        },
        ensure_ascii=False,
    ).encode()
    statut, brut = _envoyer(url, corps, cle)
    if len(brut) > _PLAFOND_REPONSE:
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    if statut == 429:
        raise _QuotaInterne
    if statut >= 400:
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.")
    try:
        document = json.loads(brut.decode())
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise AppelInterrompu("Le modèle gratuit n'a pas abouti. Réessayez.") from exc
    usage = document.get("usage") if isinstance(document, dict) else None
    return _texte_choix(document), usage if isinstance(usage, dict) else {}


def _mesure(valeur: object) -> str:
    """Nombre journalisable. Le reste, y compris un booléen, devient ``n/d``."""
    if type(valeur) is int:
        return str(valeur)
    if type(valeur) is float and valeur == valeur and valeur not in {float("inf"), float("-inf")}:
        return str(valeur)
    return "n/d"


def _journaliser(forfait: str, modele: str, usage: dict, *, repli: bool) -> None:
    """Forfait, modèle, jetons, coût. Pas le texte, pas le compte, pas la clé."""
    log.info(
        "ia forfait=%s modele=%s jetons_entree=%s jetons_sortie=%s cout=%s repli=%s",
        forfait,
        modele,
        _mesure(usage.get("prompt_tokens")),
        _mesure(usage.get("completion_tokens")),
        _mesure(usage.get("cost")),
        "oui" if repli else "non",
    )


def _repli_voulu(modele: str, exc: Exception) -> bool:
    """429 de n'importe quel modèle, ou toute erreur d'un modèle qui n'est pas ``:free``."""
    if isinstance(exc, _QuotaInterne):
        return True
    return not modele.endswith(_SUFFIXE)


def completer(
    *, systeme: str, utilisateur: str, compte: str, jetons: int = _JETONS_DEFAUT
) -> ReponseGratuite:
    """Texte du modèle du forfait. Lève une ``IaGratuiteErreur`` montrable.

    ``compte`` est l'identifiant du compte : il sert au quota du jour et à lire
    le forfait. La réservation a lieu avant l'appel HTTP. Un modèle payant qui
    échoue retombe sur le secours ``:free``, sans laisser passer une exception brute.
    """
    from ia_gratuite.quota import reserver, reserver_repli

    cle = reglage("OPENROUTER_API_KEY")
    if not cle:
        raise CleAbsente("La fonction n'est pas activée : la clé OpenRouter est absente.")
    forfait = forfait_du_compte(compte)
    principal = modele_du_forfait(forfait)
    secours = modele_secours()
    if forfait == _FORFAIT_GRATUIT and not principal.endswith(_SUFFIXE):
        raise ModeleRefuse(
            "Modèle refusé : seul un identifiant OpenRouter terminé par :free est accepté."
        )
    url = url_completion()
    reserver(compte)

    def envoyer(modele: str) -> tuple[str, dict]:
        return _un_appel(
            cle, modele, url=url, systeme=systeme, utilisateur=utilisateur, jetons=jetons
        )

    try:
        texte, usage = envoyer(principal)
    except (_QuotaInterne, AppelInterrompu) as exc:
        if not _repli_voulu(principal, exc):
            raise
        if secours == principal:
            if isinstance(exc, _QuotaInterne):
                raise QuotaGratuit(
                    "Le modèle gratuit est saturé. Réessayez dans une minute."
                ) from exc
            raise
        log.info(
            "ia forfait=%s modele=%s issue=%s",
            forfait,
            principal,
            "429" if isinstance(exc, _QuotaInterne) else "erreur",
        )
        reserver_repli()
        try:
            texte, usage = envoyer(secours)
        except _QuotaInterne as exc_secours:
            raise QuotaGratuit(
                "Le modèle gratuit est saturé. Réessayez dans une minute."
            ) from exc_secours
        _journaliser(forfait, secours, usage, repli=True)
        return ReponseGratuite(texte=texte, modele=secours)
    _journaliser(forfait, principal, usage, repli=False)
    return ReponseGratuite(texte=texte, modele=principal)
