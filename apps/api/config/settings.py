"""Configuration Django du site de consultation Sujets et corrigés.ai.

Lecture intégrale par variables d'environnement (12-factor). Sans variable,
DEBUG est éteint et les hôtes se limitent à la boucle locale : un process
oublié ne s'ouvre pas au monde. Le développement local exporte
`DJANGO_DEBUG=true` (voir `apps/api/.env.example`). En production sur Render,
fournir DATABASE_URL, DJANGO_SECRET_KEY et DJANGO_ALLOWED_HOSTS.
"""

from __future__ import annotations

import importlib
import os
import re
from collections.abc import Mapping
from datetime import timedelta
from pathlib import Path
from urllib.parse import urlsplit

import dj_database_url
from comptes.stripe_reglages import verifier_cle
from django.core.exceptions import ImproperlyConfigured

# Identifiant de compte Cloudflare : alphanumérique, jamais une URL.
_COMPTE_R2 = re.compile(r"[A-Za-z0-9]+")

BASE_DIR = Path(__file__).resolve().parent.parent


def _env_bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).lower() in ("1", "true", "yes", "on")


def _env_int(name: str, default: int, *, minimum: int, maximum: int) -> int:
    brut = (os.getenv(name) or "").strip()
    if not brut:
        return default
    try:
        valeur = int(brut)
    except ValueError as exc:
        raise ImproperlyConfigured(f"{name} doit être un entier.") from exc
    if valeur < minimum or valeur > maximum:
        raise ImproperlyConfigured(f"{name} doit être compris entre {minimum} et {maximum}.")
    return valeur


def _chemin_documents() -> Path:
    """Racine du store fichiers. `BELLECOPIE_DOCUMENTS_DIR` prime sur `BELLECOPIE_ANNALES_DIR`."""
    explicite = (os.getenv("BELLECOPIE_DOCUMENTS_DIR") or "").strip()
    if not explicite:
        explicite = (os.getenv("BELLECOPIE_ANNALES_DIR") or "").strip()
    if explicite:
        return Path(explicite).expanduser()
    # apps/api/config/settings.py → apps/api → apps → racine du dépôt.
    return BASE_DIR.parent.parent / "data"


# Défaut fermé : Render pose DJANGO_DEBUG=false explicitement ; un oubli
# d'environnement ne doit pas réouvrir les pages d'erreur ni l'hôte joker.
DEBUG = _env_bool("DJANGO_DEBUG", default=False)
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-insecure-key-change-in-prod" if DEBUG else "")
if not SECRET_KEY:
    raise ImproperlyConfigured("DJANGO_SECRET_KEY est obligatoire hors mode DEBUG.")
ALLOWED_HOSTS = [
    h.strip()
    for h in os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
    if h.strip()
]
# Hôte public Render, en plus de la liste saisie au dashboard. Le réseau privé
# est réécrit vers cet hôte par ReseauPriveMiddleware (nom interne hors liste).
_hote_render = (os.getenv("RENDER_EXTERNAL_HOSTNAME") or "").strip()
if _hote_render and _hote_render not in ALLOWED_HOSTS and "*" not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(_hote_render)
# Marque affichée (e-mails, titres, schéma OpenAPI) et origine publique par défaut.
# Changer la graphie ici suffit côté API ; côté front : apps/web/src/lib/marque.ts.
# Les identifiants techniques (`bellecopie`, `BELLECOPIE_*`) ne changent pas.
BELLECOPIE_MARQUE = "Sujets et corrigés.ai"
BELLECOPIE_SITE_URL = "https://sujet-corriges.ai"
# Domaines publics servis par le front : le nouveau et l'ancien (redirigé en 301).
DOMAINES_PUBLICS = (
    "sujet-corriges.ai",
    "www.sujet-corriges.ai",
    "labellecopie.fr",
    "www.labellecopie.fr",
)
# Le front relaie /api/* (webhook Stripe compris) : les hôtes publics sont acceptés
# en plus de la liste saisie au dashboard.
for _hote in DOMAINES_PUBLICS:
    if _hote not in ALLOWED_HOSTS and "*" not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(_hote)
_csrf_env = [o for o in os.getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if o]
# Front Next.js (proxy /api) : origine du navigateur en dev et en prod.
CSRF_TRUSTED_ORIGINS = _csrf_env or (
    ["http://localhost:3000", "http://127.0.0.1:3000"] if DEBUG else []
)
# Les deux domaines publics restent de confiance, même si la variable est posée.
for _origine in (f"https://{h}" for h in DOMAINES_PUBLICS):
    if _origine not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_origine)
SESSION_COOKIE_SAMESITE = "Lax"

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt.token_blacklist",
    "drf_spectacular",
    "catalog",
    "comptes",
    "discussions",
    "entrainement",
    "depots",
    "ia_gratuite",
]

# Même valeur que sur bellecopie-front. Vide : /api/catalog/ est refusé.
# Pas de repli AllowAny, pas de generateValue (Render en fabriquerait deux).
BELLECOPIE_FRONT_SECRET = (os.getenv("BELLECOPIE_FRONT_SECRET") or "").strip()

MIDDLEWARE = [
    "comptes.middleware.ReseauPriveMiddleware",
    "catalog.middleware.FrontSecretMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# Postgres en prod (DATABASE_URL) ; repli SQLite pour le dev local.
# Une seule base, deux schémas : auth puis catalogue, public en dernier
# (jamais devant auth). Le process web peut surcharger l'URL avec
# DATABASE_URL_RUNTIME (rôle bellecopie_runtime, sans CREATE). migrate garde
# DATABASE_URL, le propriétaire qui applique les schémas.
_url_sqlite = f"sqlite:///{BASE_DIR / 'db.sqlite3'}"
_url_runtime = (os.getenv("DATABASE_URL_RUNTIME") or "").strip()
# `config()` lit toujours DATABASE_URL dans l'environnement. Le process web
# (BELLECOPIE_DB_RUNTIME=1) doit parser l'URL runtime explicitement.
if _url_runtime and os.getenv("BELLECOPIE_DB_RUNTIME") == "1":
    _base_de_donnees = dj_database_url.parse(_url_runtime, conn_max_age=600)
else:
    _base_de_donnees = dj_database_url.config(default=_url_sqlite, conn_max_age=600)
if (_base_de_donnees.get("ENGINE") or "").endswith("postgresql"):
    _options = _base_de_donnees.setdefault("OPTIONS", {})
    _libpq = _options.get("options") or ""
    if "search_path" not in _libpq:
        _options["options"] = f"{_libpq} -c search_path=auth,catalogue,public".strip()
# conn_max_age garde la socket. Postgres (ou l'arrêt de l'instance précédente)
# peut la fermer : sans ce contrôle, la requête suivante — souvent le login —
# lève OperationalError et le BFF l'affichait comme un mot de passe faux.
_base_de_donnees["CONN_HEALTH_CHECKS"] = True
DATABASES = {"default": _base_de_donnees}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Étudiants français : i18n FR / Europe.
LANGUAGE_CODE = "fr-fr"
TIME_ZONE = "Europe/Paris"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


def resoudre_config_r2(env: Mapping[str, str] | None = None) -> dict[str, str]:
    """Lit le bucket et l'endpoint R2, noms canoniques ou alias déjà posés sur Render.

    Canonique : `R2_BUCKET`, `R2_ENDPOINT_URL`.
    Alias Render : `R2_BUCKET_NAME`, `R2_ENDPOINT`. Si aucun endpoint n'est posé,
    `R2_ACCOUNT_ID` construit `https://<id>.r2.cloudflarestorage.com`.
    Le nom canonique l'emporte quand les deux sont définis.
    """
    source = os.environ if env is None else env

    def premier(*noms: str) -> str:
        for nom in noms:
            valeur = (source.get(nom) or "").strip()
            if valeur:
                return valeur
        return ""

    endpoint = premier("R2_ENDPOINT_URL", "R2_ENDPOINT")
    if not endpoint:
        compte = premier("R2_ACCOUNT_ID")
        if compte and _COMPTE_R2.fullmatch(compte):
            endpoint = f"https://{compte}.r2.cloudflarestorage.com"
    return {
        "bucket": premier("R2_BUCKET", "R2_BUCKET_NAME"),
        "endpoint_url": endpoint,
        "access_key_id": premier("R2_ACCESS_KEY_ID"),
        "secret_access_key": premier("R2_SECRET_ACCESS_KEY"),
    }


# Documents hors base (PDF / Markdown). Défaut : disque local, aucun secret R2 requis.
# Contrat : docs/LOCAL-DOCS-R2.md. Le modèle Document a été retiré (migration 0004).
DOCUMENT_STORAGE = (os.getenv("DOCUMENT_STORAGE") or "local").strip().lower()
if DOCUMENT_STORAGE not in {"local", "r2"}:
    raise ImproperlyConfigured("DOCUMENT_STORAGE doit valoir « local » ou « r2 ».")
BELLECOPIE_DOCUMENTS_DIR = _chemin_documents()
_config_r2 = resoudre_config_r2()
R2_BUCKET = _config_r2["bucket"]
R2_ENDPOINT_URL = _config_r2["endpoint_url"]
R2_ACCESS_KEY_ID = _config_r2["access_key_id"]
R2_SECRET_ACCESS_KEY = _config_r2["secret_access_key"]
R2_PRESIGN_TTL_SECONDS = _env_int("R2_PRESIGN_TTL_SECONDS", 3600, minimum=1, maximum=604800)

# AllowAny reste le défaut DRF : /api/auth/ pose ses propres classes, et
# /healthz n'est pas une vue DRF. /api/catalog/ est refusé sans
# X-Bellecopie-Front (middleware), y compris si BELLECOPIE_FRONT_SECRET est vide.
# Le plafond anonyme ne remplace pas ce secret. Le navigateur n'envoie pas de JWT :
# Next les garde dans un cookie HttpOnly.
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 100,  # l'accueil suit les pages (apps/web/src/lib/api.ts)
    "DEFAULT_THROTTLE_CLASSES": ["config.limitation.LectureAnonyme"],
    "EXCEPTION_HANDLER": "config.limitation.gestionnaire_exceptions",
    "DEFAULT_THROTTLE_RATES": {
        # Lecture du catalogue, par adresse. Large : une navigation d'étudiant
        # ne doit pas s'y heurter. Les vues fonction (sujet, document) partagent
        # cette portée.
        "anon": os.getenv("API_THROTTLE_ANON", "600/min"),
        # Lien de confirmation et lien de réinitialisation consommé, par IP.
        # Ces gestes sont rares ; le BFF n'y distingue pas les clients.
        "auth": os.getenv("API_THROTTLE_AUTH", "30/min"),
        # Échecs de POST /api/auth/jeton/, par adresse e-mail. Un succès ne compte pas.
        "connexion": os.getenv("API_THROTTLE_CONNEXION", "10/min"),
        # Inscription, connexion et demande de réinitialisation, tous clients
        # confondus. Le BFF partage une IP : la clé n'est pas l'adresse du client.
        "auth_anonyme": os.getenv("API_THROTTLE_AUTH_ANONYME", "300/min"),
        # POST /api/auth/inscription/, par adresse e-mail.
        "inscription": os.getenv("API_THROTTLE_INSCRIPTION", "10/min"),
        # POST /api/auth/mot-de-passe/oublie/, par adresse e-mail.
        "reinitialisation": os.getenv("API_THROTTLE_REINITIALISATION", "5/min"),
        # POST /api/auth/jeton/rafraichir/, par empreinte du jeton.
        "rafraichissement": os.getenv("API_THROTTLE_RAFRAICHISSEMENT", "30/min"),
        # POST /api/auth/jeton/revoquer/, par empreinte du jeton.
        "revocation": os.getenv("API_THROTTLE_REVOCATION", "30/min"),
        # Connexion fournisseur, par IP du BFF.
        "fournisseur": os.getenv("API_THROTTLE_FOURNISSEUR", "120/min"),
        # GET /api/auth/export/, par compte.
        "export": os.getenv("API_THROTTLE_EXPORT", "10/min"),
        # Essais faux du mot de passe actuel, par compte, partagés entre
        # POST /api/auth/mot-de-passe/ et DELETE /api/auth/compte/.
        # Bas : une session volée ne doit pas servir d'oracle illimité.
        "changement_mot_de_passe": os.getenv("API_THROTTLE_CHANGEMENT_MOT_DE_PASSE", "5/min"),
        # Demandes de lien de confirmation, par compte. Le BFF partage une IP.
        "verification_email": os.getenv("API_THROTTLE_VERIFICATION_EMAIL", "5/min"),
        # Écritures des discussions, par compte (le BFF partage une seule IP).
        "discussion": os.getenv("API_THROTTLE_DISCUSSION", "20/min"),
        # POST qui appellent le rédacteur, par compte. Le dépôt de contenu
        # seul reste sur `discussion`. Défaut bas : l'appel peut être payant.
        "redaction_ia": os.getenv("API_THROTTLE_REDACTION_IA", "5/min"),
        # Génération d'un sujet inédit, par compte. Hors-ligne, aucun appel ;
        # avec BELLECOPIE_GENERATEUR_SUJET=moteur, la requête peut facturer.
        "entrainement": os.getenv("API_THROTTLE_ENTRAINEMENT", "5/min"),
        # Aide sur un corrigé ou une question, par compte et par minute.
        # Les quotas du jour (BELLECOPIE_OPENROUTER_*) sont un autre plafond.
        "aide_ia": os.getenv("API_THROTTLE_AIDE_IA", "5/min"),
        # Validation ou annulation d'un corrigé, par compte vérifié.
        "validation": os.getenv("API_THROTTLE_VALIDATION", "30/min"),
        # Dépôt d'une copie, par compte. Le placeholder est local ; un notateur
        # branché plus tard peut appeler un modèle, d'où un plafond bas.
        "depot": os.getenv("API_THROTTLE_DEPOT", "10/min"),
        # Checkout et portail Stripe, par compte. Le webhook n'est pas dans DRF.
        "abonnement": os.getenv("API_THROTTLE_ABONNEMENT", "10/min"),
    },
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# Révocation réelle au logout : rotation + blacklist. Sans ça un refresh copié
# resterait valide jusqu'à son exp. Durées : défauts SimpleJWT (5 min / 1 jour).
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=5),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "UPDATE_LAST_LOGIN": True,
    "AUTH_HEADER_TYPES": ("Bearer",),
}

# Schéma OpenAPI + Swagger UI (drf-spectacular) : introspection des vues DRF.
# /api/schema/ et /api/docs/ ne répondent que si DEBUG (config.urls).
SPECTACULAR_SETTINGS = {
    "TITLE": f"{BELLECOPIE_MARQUE} — API catalogue",
    "DESCRIPTION": (
        "API publique en lecture seule : catalogue des épreuves ingérées, détail, "
        "liens officiels sujet/rapport, corrigés hébergés, "
        "documents fichiers (disque local ou Cloudflare R2)."
    ),
    "VERSION": "1.0.0",
}

# Sécurité en prod (derrière le proxy TLS de Render).
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = True
    # La sonde Render est un GET HTTP direct. Un 301 compterait comme « sain »
    # (2xx/3xx) sans jamais exécuter le SELECT 1.
    SECURE_REDIRECT_EXEMPT = [r"^healthz$"]
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # HSTS prudent (1 h) : tout passe déjà en TLS chez Render. Monter la durée
    # (et inclure les sous-domaines) une fois le domaine définitif stabilisé.
    SECURE_HSTS_SECONDS = int(os.getenv("DJANGO_HSTS_SECONDS", "3600"))


# Domaines dont la confirmation d'adresse attribue le rôle « verifie ».
# `ac-*.fr` : une académie et ses sous-domaines (`ac-paris.fr`, `lycee.ac-paris.fr`).
# Pour compléter sans retirer les défauts :
#   BELLECOPIE_DOMAINES_EMAIL_VERIFIE=+ens.psl.eu,polytechnique.edu
# Pour remplacer toute la liste : la même variable, sans « + ».
_DOMAINES_EMAIL_VERIFIE_DEFAUT = (
    "ac-*.fr",
    "education.gouv.fr",
    "enseignementsup-recherche.gouv.fr",
    "cnrs.fr",
    "inria.fr",
    "inserm.fr",
    "cea.fr",
)


def _liste_domaines(brut: str) -> list[str]:
    texte = brut.strip()
    if not texte:
        return list(_DOMAINES_EMAIL_VERIFIE_DEFAUT)
    if texte.startswith("+"):
        extra = [motif.strip().lower() for motif in texte[1:].split(",") if motif.strip()]
        return [*_DOMAINES_EMAIL_VERIFIE_DEFAUT, *extra]
    return [motif.strip().lower() for motif in texte.split(",") if motif.strip()]


DOMAINES_EMAIL_VERIFIE = _liste_domaines(os.getenv("BELLECOPIE_DOMAINES_EMAIL_VERIFIE") or "")

# Durée de vie du lien de confirmation (signature et colonne `expire_le`).
VERIFICATION_EMAIL_MAX_AGE_SECONDS = _env_int(
    "VERIFICATION_EMAIL_MAX_AGE_SECONDS",
    86_400,
    minimum=60,
    maximum=604_800,
)


def _origine_publique() -> str:
    """Origine du lien envoyé par e-mail. Jamais lue dans la requête (pas d'URL ouverte)."""
    brut = (os.getenv("BELLECOPIE_ORIGINE_PUBLIQUE") or "").strip().rstrip("/")
    if not brut:
        brut = "http://127.0.0.1:3000" if DEBUG else BELLECOPIE_SITE_URL
    morceaux = urlsplit(brut)
    if morceaux.scheme not in {"http", "https"} or not morceaux.hostname:
        raise ImproperlyConfigured("BELLECOPIE_ORIGINE_PUBLIQUE doit être une origine http(s).")
    if morceaux.username or morceaux.password or morceaux.query or morceaux.fragment:
        raise ImproperlyConfigured("BELLECOPIE_ORIGINE_PUBLIQUE ne porte ni secret ni requête.")
    if morceaux.path not in {"", "/"}:
        raise ImproperlyConfigured("BELLECOPIE_ORIGINE_PUBLIQUE est une origine, pas un chemin.")
    return brut


BELLECOPIE_ORIGINE_PUBLIQUE = _origine_publique()

# Envoi : console en DEBUG si rien n'est posé (le lien s'affiche dans le terminal).
# Hors DEBUG, SMTP Django. Render n'a pas de service d'e-mail : sans EMAIL_HOST,
# l'envoi échoue et le rôle n'est pas attribué. Aucun compte tiers n'est créé ici.
_backend_email = (os.getenv("DJANGO_EMAIL_BACKEND") or "").strip()
if not _backend_email:
    _backend_email = (
        "django.core.mail.backends.console.EmailBackend"
        if DEBUG
        else "django.core.mail.backends.smtp.EmailBackend"
    )
EMAIL_BACKEND = _backend_email
EMAIL_HOST = (os.getenv("EMAIL_HOST") or "").strip()
EMAIL_PORT = _env_int("EMAIL_PORT", 587, minimum=1, maximum=65535)
EMAIL_HOST_USER = (os.getenv("EMAIL_HOST_USER") or "").strip()
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD") or ""
EMAIL_USE_TLS = _env_bool("EMAIL_USE_TLS", default=True)
EMAIL_TIMEOUT = _env_int("EMAIL_TIMEOUT", 10, minimum=1, maximum=120)
# Adresse sur l'ancien domaine : c'est le seul dont l'envoi est configuré.
# Seul le nom affiché suit la marque.
DEFAULT_FROM_EMAIL = (
    os.getenv("DEFAULT_FROM_EMAIL") or f"{BELLECOPIE_MARQUE} <ne-pas-repondre@labellecopie.fr>"
).strip()

# Dépôt de copie : un PDF jusqu'à 8 Mo. Le défaut Django (2,5 Mo) répondrait
# avant la vue, hors JSON.
DATA_UPLOAD_MAX_MEMORY_SIZE = 9 * 1024 * 1024

# inline : le placeholder note dans la requête. file : la ligne reste `en_file`
# jusqu'à `manage.py noter_depots` (un modèle lent dépasse le timeout gunicorn).
DEPOT_PLANIFICATION = (os.getenv("DEPOT_PLANIFICATION") or "inline").strip().lower()
if DEPOT_PLANIFICATION not in {"inline", "file"}:
    raise ImproperlyConfigured("DEPOT_PLANIFICATION vaut « inline » ou « file ».")


def _notateur_depot():
    """Callable `BELLECOPIE_NOTATEUR_DEPOT=module.fonction`, ou None (placeholder)."""
    chemin = (os.getenv("BELLECOPIE_NOTATEUR_DEPOT") or "").strip()
    if not chemin:
        return None
    module_nom, _, attribut = chemin.rpartition(".")
    if not module_nom or not attribut:
        raise ImproperlyConfigured("BELLECOPIE_NOTATEUR_DEPOT doit être un chemin module.fonction.")
    try:
        module = importlib.import_module(module_nom)
        fonction = getattr(module, attribut)
    except (ImportError, AttributeError) as exc:
        raise ImproperlyConfigured("BELLECOPIE_NOTATEUR_DEPOT est introuvable.") from exc
    if not callable(fonction):
        raise ImproperlyConfigured("BELLECOPIE_NOTATEUR_DEPOT n'est pas appelable.")
    return fonction


NOTATEUR_DEPOT = _notateur_depot()

# STRIPE_MODE=test par défaut. test refuse sk_live_, live refuse sk_test_.
# Sans clé, le paiement reste fermé : pas d'erreur au boot.
_STRIPE_SECRET_KEY = (os.getenv("STRIPE_SECRET_KEY") or "").strip()
STRIPE_MODE = verifier_cle(os.getenv("STRIPE_MODE"), _STRIPE_SECRET_KEY)
STRIPE_SECRET_KEY = _STRIPE_SECRET_KEY
STRIPE_WEBHOOK_SECRET = (os.getenv("STRIPE_WEBHOOK_SECRET") or "").strip()
STRIPE_PRICE_PRO = (os.getenv("STRIPE_PRICE_PRO") or "").strip()
# Anciens noms (forfaits « max5 » / « max20 », renommés Max / Ultra) acceptés en repli.
STRIPE_PRICE_MAX = (os.getenv("STRIPE_PRICE_MAX") or os.getenv("STRIPE_PRICE_MAX5") or "").strip()
STRIPE_PRICE_ULTRA = (
    os.getenv("STRIPE_PRICE_ULTRA") or os.getenv("STRIPE_PRICE_MAX20") or ""
).strip()
