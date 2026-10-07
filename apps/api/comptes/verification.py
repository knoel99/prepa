"""Vérifie les quatre fournisseurs à partir des pages officielles citées.

Google — jeton d'identité GIS, pas un code d'autorisation :
https://developers.google.com/identity/gsi/web/guides/overview
https://developers.google.com/identity/gsi/web/guides/verify-google-id-token

Apple — échange du code, puis signature du jeton d'identité :
https://developer.apple.com/documentation/signinwithapplejs
https://developer.apple.com/documentation/signinwithapplerestapi/generate-and-validate-tokens
https://developer.apple.com/documentation/signinwithapplerestapi/fetch-apple's-public-key-for-verifying-token-signature

GitHub — flux web, code + PKCE, puis GET /user :
https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps

OpenAI — code + PKCE, découverte, jeton d'identité :
https://developers.openai.com/siwc/website

Aucun jeton brut n'est conservé. Un fournisseur sans identifiant lève
FournisseurIndisponible et n'empêche pas les autres.
"""

from __future__ import annotations

import base64
import json
import logging
import time
import urllib.error
import urllib.request
from urllib.parse import urlencode, urlsplit

import jwt
from jwt import PyJWKSet, get_unverified_header

from .config_fournisseurs import config_fournisseurs
from .identite import (
    FournisseurIndisponible,
    VerificationFournisseurEchouee,
    resoudre_compte,
)

log = logging.getLogger(__name__)

# Découverte publiée par la page Sign in with ChatGPT. Les autres URL en sortent.
DECOUVERTE_OPENAI = "https://auth.openai.com/.well-known/openid-configuration"

APPLE_JETON = "https://appleid.apple.com/auth/token"
APPLE_CLES = "https://appleid.apple.com/auth/keys"
EMETTEUR_APPLE = "https://appleid.apple.com"

GITHUB_AUTORISER = "https://github.com/login/oauth/authorize"
GITHUB_JETON = "https://github.com/login/oauth/access_token"
GITHUB_UTILISATEUR = "https://api.github.com/user"
_URLSAFE = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_")

EMETTEUR_GOOGLE = "https://accounts.google.com"
_ISS_GOOGLE = {EMETTEUR_GOOGLE, "accounts.google.com"}

_DELAI_SECONDES = 10
_decouverte_cache: dict = {"expire": 0.0, "document": None}


class _SansRedirection(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ARG002
        return None


class HttpDefaut:
    """HTTP bloquant, sans redirection : le jeton ne suit pas une autre origine."""

    def __init__(self) -> None:
        self._ouvreur = urllib.request.build_opener(_SansRedirection)

    def envoyer(
        self,
        url: str,
        *,
        methode: str = "GET",
        corps: str | None = None,
        entetes: dict | None = None,
    ) -> dict:
        headers = {"Accept": "application/json", "User-Agent": "bellecopie"}
        if corps is not None:
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        if entetes:
            headers.update(entetes)
        requete = urllib.request.Request(
            url,
            data=None if corps is None else corps.encode(),
            headers=headers,
            method=methode,
        )
        try:
            with self._ouvreur.open(requete, timeout=_DELAI_SECONDES) as reponse:
                if getattr(reponse, "status", 200) >= 400:
                    raise VerificationFournisseurEchouee
                brut = reponse.read()
        except urllib.error.HTTPError as exc:
            raise VerificationFournisseurEchouee from exc
        except urllib.error.URLError as exc:
            raise VerificationFournisseurEchouee from exc
        try:
            document = json.loads(brut.decode())
        except (UnicodeError, json.JSONDecodeError) as exc:
            raise VerificationFournisseurEchouee from exc
        if not isinstance(document, dict):
            raise VerificationFournisseurEchouee
        return document


http_defaut = HttpDefaut()


def reinitialiser_decouverte() -> None:
    _decouverte_cache["expire"] = 0.0
    _decouverte_cache["document"] = None


def _http(client):
    return client or http_defaut


def _exiger_urlsafe(valeur: str, longueur_min: int, longueur_max: int) -> None:
    if not isinstance(valeur, str) or not longueur_min <= len(valeur) <= longueur_max:
        raise VerificationFournisseurEchouee
    if any(caractere not in _URLSAFE for caractere in valeur):
        raise VerificationFournisseurEchouee


def _exiger_etat(etat: str) -> None:
    _exiger_urlsafe(etat, 16, 200)


def _exiger_defi(defi: str) -> None:
    # La page GitHub : empreinte SHA-256, 43 caractères, méthode S256.
    _exiger_urlsafe(defi, 43, 43)


def _texte_non_vide(valeur) -> bool:
    return isinstance(valeur, str) and bool(valeur)


def _exiger_redirect(uri: str, chemin: str) -> None:
    if not isinstance(uri, str):
        raise VerificationFournisseurEchouee
    morceaux = urlsplit(uri)
    if morceaux.scheme not in {"https", "http"} or not morceaux.hostname:
        raise VerificationFournisseurEchouee
    if morceaux.scheme == "http" and morceaux.hostname not in {"localhost", "127.0.0.1"}:
        raise VerificationFournisseurEchouee
    if morceaux.username or morceaux.password or morceaux.fragment or morceaux.query:
        raise VerificationFournisseurEchouee
    if morceaux.path != chemin:
        raise VerificationFournisseurEchouee


def _cle_jwks(jeton: str, document: dict, algorithmes: set[str]):
    try:
        entete = get_unverified_header(jeton)
    except jwt.PyJWTError as exc:
        raise VerificationFournisseurEchouee from exc
    algorithme = entete.get("alg")
    if algorithme not in algorithmes:
        raise VerificationFournisseurEchouee
    try:
        ensemble = PyJWKSet.from_dict(document)
    except jwt.PyJWTError as exc:
        raise VerificationFournisseurEchouee from exc
    kid = entete.get("kid")
    for cle in ensemble.keys:
        if kid is None or cle.key_id == kid:
            return cle.key, algorithme
    raise VerificationFournisseurEchouee


def verifier_jeton_identite(
    jeton: str,
    *,
    document_jwks: dict,
    audience: str,
    emetteur: str,
    algorithmes: set[str],
    nonce: str | None = None,
) -> dict:
    cle, algorithme = _cle_jwks(jeton, document_jwks, algorithmes)
    try:
        claims = jwt.decode(
            jeton,
            cle,
            algorithms=[algorithme],
            audience=audience,
            issuer=emetteur,
            leeway=5,
            options={"require": ["sub", "exp", "iat"]},
        )
    except jwt.PyJWTError as exc:
        raise VerificationFournisseurEchouee from exc
    sujet = claims.get("sub")
    if not isinstance(sujet, str) or not sujet:
        raise VerificationFournisseurEchouee
    if nonce is not None and claims.get("nonce") != nonce:
        raise VerificationFournisseurEchouee
    return claims


def _verifier_jeton_google(credential: str, client_id: str) -> dict:
    """verify_oauth2_token, comme l'exemple Python de la page Google.

    L'import reste local : une bibliothèque absente ferme Google, pas le mot de passe.
    La cause (ImportError) est journalisée ; la réponse HTTP reste neutre.
    """
    try:
        from google.auth.transport import requests as demandes_google
        from google.oauth2 import id_token
    except ImportError as exc:
        log.exception("Vérification Google impossible : %s: %s", type(exc).__name__, exc)
        raise FournisseurIndisponible from exc
    try:
        info = id_token.verify_oauth2_token(credential, demandes_google.Request(), client_id)
    except Exception as exc:
        raise VerificationFournisseurEchouee from exc
    if not isinstance(info, dict):
        raise VerificationFournisseurEchouee
    return info


def terminer_google(credential: str) -> object:
    cfg = config_fournisseurs()
    if not cfg.google_pret:
        raise FournisseurIndisponible
    if not isinstance(credential, str) or not credential or credential.count(".") != 2:
        raise VerificationFournisseurEchouee
    info = _verifier_jeton_google(credential, cfg.google_client_id)
    # La page demande iss en plus : l'exemple Python ne le cite que pour aud et exp.
    if info.get("iss") not in _ISS_GOOGLE:
        raise VerificationFournisseurEchouee
    sujet = info.get("sub")
    if not isinstance(sujet, str) or not sujet:
        raise VerificationFournisseurEchouee
    email = info.get("email") if isinstance(info.get("email"), str) else None
    return resoudre_compte(
        fournisseur="google",
        emetteur=EMETTEUR_GOOGLE,
        identifiant_client=cfg.google_client_id,
        sujet=sujet,
        email=email,
    )


def secret_client_apple(cfg) -> str:
    """JWT ES256 : en-tête kid, iss = équipe, sub = client, aud = appleid.

    Page « Creating a client secret », liée par l'échange de jetons Apple.
    Durée courte : le plafond documenté est 15 777 000 secondes.
    """
    maintenant = int(time.time())
    try:
        jeton = jwt.encode(
            {
                "iss": cfg.apple_team_id,
                "iat": maintenant,
                "exp": maintenant + 3600,
                "aud": EMETTEUR_APPLE,
                "sub": cfg.apple_client_id,
            },
            cfg.apple_private_key,
            algorithm="ES256",
            headers={"alg": "ES256", "kid": cfg.apple_key_id},
        )
    except jwt.PyJWTError as exc:
        raise FournisseurIndisponible from exc
    if isinstance(jeton, bytes):
        return jeton.decode()
    return jeton


def _nonce_apple(claims: dict, nonce: str) -> None:
    """La page id_token : nonce obligatoire si nonce_supported est vrai."""
    recu = claims.get("nonce")
    if isinstance(recu, str) and recu:
        if recu != nonce:
            raise VerificationFournisseurEchouee
        return
    if claims.get("nonce_supported") is True:
        raise VerificationFournisseurEchouee


def terminer_apple(code: str, redirect_uri: str, nonce: str, *, http=None) -> object:
    cfg = config_fournisseurs()
    if not cfg.apple_pret:
        raise FournisseurIndisponible
    if not isinstance(code, str) or not code or not isinstance(nonce, str) or not nonce:
        raise VerificationFournisseurEchouee
    _exiger_redirect(redirect_uri, "/compte/oauth/apple/retour")
    client = _http(http)
    # Les applis web obtiennent le jeton d'identité en validant le code.
    try:
        secret = secret_client_apple(cfg)
    except FournisseurIndisponible:
        raise
    corps = urlencode(
        {
            "client_id": cfg.apple_client_id,
            "client_secret": secret,
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": redirect_uri,
        }
    )
    reponse = client.envoyer(APPLE_JETON, methode="POST", corps=corps)
    jeton = reponse.get("id_token")
    if not isinstance(jeton, str) or not jeton:
        raise VerificationFournisseurEchouee
    cles = client.envoyer(APPLE_CLES)
    claims = verifier_jeton_identite(
        jeton,
        document_jwks=cles,
        audience=cfg.apple_client_id,
        emetteur=EMETTEUR_APPLE,
        algorithmes={"ES256"},
        nonce=None,
    )
    _nonce_apple(claims, nonce)
    email = claims.get("email") if isinstance(claims.get("email"), str) else None
    sujet = claims["sub"]
    return resoudre_compte(
        fournisseur="apple",
        emetteur=EMETTEUR_APPLE,
        identifiant_client=cfg.apple_client_id,
        sujet=sujet,
        email=email,
    )


def url_autorisation_github(etat: str, defi: str, redirect_uri: str) -> str:
    cfg = config_fournisseurs()
    if not cfg.github_pret:
        raise FournisseurIndisponible
    _exiger_etat(etat)
    _exiger_defi(defi)
    _exiger_redirect(redirect_uri, "/compte/oauth/github/retour")
    # `user` est le périmètre nommé par la page pour une autorisation déjà vue.
    parametres = urlencode(
        {
            "client_id": cfg.github_client_id,
            "redirect_uri": redirect_uri,
            "scope": "user",
            "state": etat,
            "code_challenge": defi,
            "code_challenge_method": "S256",
        }
    )
    return f"{GITHUB_AUTORISER}?{parametres}"


def terminer_github(code: str, redirect_uri: str, verificateur: str, *, http=None) -> object:
    cfg = config_fournisseurs()
    if not cfg.github_pret:
        raise FournisseurIndisponible
    if not _texte_non_vide(code) or not _texte_non_vide(verificateur):
        raise VerificationFournisseurEchouee
    _exiger_redirect(redirect_uri, "/compte/oauth/github/retour")
    client = _http(http)
    corps = urlencode(
        {
            "client_id": cfg.github_client_id,
            "client_secret": cfg.github_client_secret,
            "code": code,
            "redirect_uri": redirect_uri,
            "code_verifier": verificateur,
        }
    )
    reponse = client.envoyer(
        GITHUB_JETON,
        methode="POST",
        corps=corps,
        entetes={"Accept": "application/json"},
    )
    if reponse.get("error"):
        raise VerificationFournisseurEchouee
    jeton = reponse.get("access_token")
    if not isinstance(jeton, str) or not jeton:
        raise VerificationFournisseurEchouee
    # La page : revalider l'identité avec ce jeton, via GET /user. Pas d'autre URL.
    profil = client.envoyer(
        GITHUB_UTILISATEUR,
        entetes={"Authorization": f"Bearer {jeton}", "Accept": "application/json"},
    )
    identifiant = profil.get("id")
    if not isinstance(identifiant, int):
        raise VerificationFournisseurEchouee
    email = profil.get("email") if isinstance(profil.get("email"), str) else None
    return resoudre_compte(
        fournisseur="github",
        emetteur="https://api.github.com",
        identifiant_client=cfg.github_client_id,
        sujet=str(identifiant),
        email=email,
    )


def decouverte_openai(*, http=None) -> dict:
    maintenant = time.time()
    document = _decouverte_cache["document"]
    if isinstance(document, dict) and _decouverte_cache["expire"] > maintenant:
        return document
    client = _http(http)
    frais = client.envoyer(DECOUVERTE_OPENAI)
    for cle in ("issuer", "authorization_endpoint", "token_endpoint", "jwks_uri"):
        if not isinstance(frais.get(cle), str) or not frais[cle].startswith("https://"):
            raise VerificationFournisseurEchouee
    _decouverte_cache["document"] = frais
    _decouverte_cache["expire"] = maintenant + 3600
    return frais


def _encoder_composant(valeur: str) -> str:
    """Même encodage que URLSearchParams de la page OpenAI, pour le secret Basic."""
    return urlencode({"value": valeur})[len("value=") :]


def url_autorisation_openai(
    etat: str, defi: str, nonce: str, redirect_uri: str, *, http=None
) -> str:
    cfg = config_fournisseurs()
    if not cfg.openai_pret:
        raise FournisseurIndisponible
    _exiger_etat(etat)
    _exiger_defi(defi)
    _exiger_etat(nonce)
    _exiger_redirect(redirect_uri, "/compte/oauth/openai/retour")
    document = decouverte_openai(http=http)
    parametres = urlencode(
        {
            "client_id": cfg.openai_client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": "openid profile email",
            "state": etat,
            "code_challenge": defi,
            "code_challenge_method": "S256",
            "nonce": nonce,
        }
    )
    return f"{document['authorization_endpoint']}?{parametres}"


def terminer_openai(
    code: str,
    redirect_uri: str,
    verificateur: str,
    nonce: str,
    *,
    http=None,
) -> object:
    cfg = config_fournisseurs()
    if not cfg.openai_pret:
        raise FournisseurIndisponible
    if not _texte_non_vide(code) or not _texte_non_vide(verificateur):
        raise VerificationFournisseurEchouee
    if not _texte_non_vide(nonce):
        raise VerificationFournisseurEchouee
    _exiger_redirect(redirect_uri, "/compte/oauth/openai/retour")
    client = _http(http)
    document = decouverte_openai(http=http)
    champs = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
        "client_id": cfg.openai_client_id,
        "code_verifier": verificateur,
    }
    entetes = {"Accept": "application/json"}
    if cfg.openai_client_secret:
        # Confidentiel : secret uniquement dans Authorization: Basic. Pas dans le corps.
        identifiant = _encoder_composant(cfg.openai_client_id)
        secret = _encoder_composant(cfg.openai_client_secret)
        paire = f"{identifiant}:{secret}"
        entetes["Authorization"] = "Basic " + base64.b64encode(paire.encode()).decode("ascii")
    reponse = client.envoyer(
        document["token_endpoint"],
        methode="POST",
        corps=urlencode(champs),
        entetes=entetes,
    )
    jeton = reponse.get("id_token")
    if not isinstance(jeton, str) or not jeton:
        raise VerificationFournisseurEchouee
    cles = client.envoyer(document["jwks_uri"])
    claims = verifier_jeton_identite(
        jeton,
        document_jwks=cles,
        audience=cfg.openai_client_id,
        emetteur=document["issuer"],
        algorithmes={"RS256", "ES256", "PS256"},
        nonce=nonce,
    )
    email = claims.get("email") if isinstance(claims.get("email"), str) else None
    return resoudre_compte(
        fournisseur="openai",
        emetteur=document["issuer"],
        identifiant_client=cfg.openai_client_id,
        sujet=claims["sub"],
        email=email,
    )
