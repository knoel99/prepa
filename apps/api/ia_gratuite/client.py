"""Client HTTP vers OpenRouter, sans SDK.

La clé vient de ``OPENROUTER_API_KEY`` (environnement, sinon le ``.env`` de la
racine). Un identifiant qui ne finit pas par ``:free`` est refusé avant tout
appel. Sur 429, un second modèle ``:free`` est essayé une fois. Le corps lu
est borné : la réponse ne peut pas gonfler le process.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from django.conf import settings

URL_DEFAUT = "https://openrouter.ai/api/v1/chat/completions"
MODELE_DEFAUT = "google/gemma-4-31b-it:free"
MODELE_SECOURS_DEFAUT = "nvidia/nemotron-3-super-120b-a12b:free"
_SUFFIXE = ":free"
_DELAI_SECONDES = 20
# Au-delà, on abandonne : un modèle gratuit ne doit pas remplir la RAM.
_PLAFOND_REPONSE = 64 * 1024
_JETONS_DEFAUT = 1200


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


def modeles() -> tuple[str, str]:
    """Paire (principal, secours). Les deux sont validés, même si la clé manque."""
    principal = modele_gratuit(reglage("BELLECOPIE_OPENROUTER_MODELE") or MODELE_DEFAUT)
    secours = modele_gratuit(
        reglage("BELLECOPIE_OPENROUTER_MODELE_SECOURS") or MODELE_SECOURS_DEFAUT
    )
    return principal, secours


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
) -> str:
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
    return _texte_choix(document)


def completer(
    *, systeme: str, utilisateur: str, compte: str, jetons: int = _JETONS_DEFAUT
) -> ReponseGratuite:
    """Texte du modèle gratuit. Lève une ``IaGratuiteErreur`` montrable.

    ``compte`` est l'identifiant du compte (le plafond du jour est global, le
    quota est par compte). La réservation a lieu avant l'appel HTTP.
    """
    from ia_gratuite.quota import reserver, reserver_repli

    cle = reglage("OPENROUTER_API_KEY")
    if not cle:
        raise CleAbsente("La fonction n'est pas activée : la clé OpenRouter est absente.")
    principal, secours = modeles()
    url = url_completion()
    reserver(compte)
    try:
        return ReponseGratuite(
            texte=_un_appel(
                cle, principal, url=url, systeme=systeme, utilisateur=utilisateur, jetons=jetons
            ),
            modele=principal,
        )
    except _QuotaInterne:
        pass
    if secours == principal:
        raise QuotaGratuit("Le modèle gratuit est saturé. Réessayez dans une minute.")
    reserver_repli()
    try:
        return ReponseGratuite(
            texte=_un_appel(
                cle, secours, url=url, systeme=systeme, utilisateur=utilisateur, jetons=jetons
            ),
            modele=secours,
        )
    except _QuotaInterne as exc:
        raise QuotaGratuit("Le modèle gratuit est saturé. Réessayez dans une minute.") from exc
