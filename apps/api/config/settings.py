"""Configuration Django du site de consultation Sujets et corrigés.ai.

Lecture intégrale par variables d'environnement (12-factor). Sans variable,
DEBUG est éteint et les hôtes se limitent à la boucle locale : un process
oublié ne s'ouvre pas au monde. Le développement local exporte
`DJANGO_DEBUG=true` (voir `apps/api/.env.example`). En production sur Render,
fournir DATABASE_URL, DJANGO_SECRET_KEY et DJANGO_ALLOWED_HOSTS.
"""

from __future__ import annotations

import os
import re
from collections.abc import Mapping
from pathlib import Path

import dj_database_url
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
    """Racine du store fichiers (`BELLECOPIE_DOCUMENTS_DIR`), `<dépôt>/data` par défaut."""
    explicite = (os.getenv("BELLECOPIE_DOCUMENTS_DIR") or "").strip()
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
# Marque affichée (titre du schéma OpenAPI). Côté front : apps/web/src/lib/marque.ts.
# Les identifiants techniques (`bellecopie`, `BELLECOPIE_*`) ne changent pas.
BELLECOPIE_MARQUE = "Sujets et corrigés.ai"
# Domaine public du front, accepté en plus de la liste du dashboard. Le relais du front
# arrive sans X-Forwarded-For : ReseauPriveMiddleware présente alors l'hôte Render.
# ponytail : gardé sans preuve d'usage — le retirer si les journaux Render ne montrent
# aucun 400 DisallowedHost sur ce nom. L'ancien domaine (labellecopie.fr) n'est plus listé.
DOMAINES_PUBLICS = ("sujet-corriges.ai", "www.sujet-corriges.ai")
for _hote in DOMAINES_PUBLICS:
    if _hote not in ALLOWED_HOSTS and "*" not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(_hote)
# Seuls les formulaires de l'admin passent par le CSRF : les vues DRF n'authentifient
# personne. À poser seulement si l'admin est servi derrière un autre domaine.
CSRF_TRUSTED_ORIGINS = [o for o in os.getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if o]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "drf_spectacular",
    "catalog",
    # Fonctions retirées : modèles et migrations gardés jusqu'à l'export du propriétaire
    # (docs/POSTGRES-ET-EXPORT.md). Rien ne les lit ni ne les écrit.
    "comptes",
    "discussions",
]

# Même valeur que sur bellecopie-front. Vide : /api/catalog/ est refusé.
# Pas de repli AllowAny, pas de generateValue (Render en fabriquerait deux).
BELLECOPIE_FRONT_SECRET = (os.getenv("BELLECOPIE_FRONT_SECRET") or "").strip()

MIDDLEWARE = [
    # Dernier sur la réponse.
    "config.compression.GzipJsonMiddleware",
    "config.middleware.ReseauPriveMiddleware",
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
# peut la fermer : sans ce contrôle, la requête suivante lève OperationalError.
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

# /api/catalog/ est refusé sans X-Bellecopie-Front (middleware), y compris si
# BELLECOPIE_FRONT_SECRET est vide. Le plafond de débit ne remplace pas ce secret.
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    # 80 : une page HTML de /epreuves reste sous 100 Ko avec des URL de banque.
    # Mesuré 102877 octets pour 100 lignes, 2026-11-12.
    "PAGE_SIZE": 80,
    "DEFAULT_THROTTLE_CLASSES": [
        "config.limitation.LectureVisiteur",
        "config.limitation.LectureServeur",
    ],
    "DEFAULT_THROTTLE_RATES": {
        # Par visiteur (X-Bellecopie-Client). Large : un étudiant ne doit pas s'y heurter.
        "anon": os.getenv("API_THROTTLE_ANON", "600/min"),
        # Appels du serveur Next sans adresse de visiteur (rendu serveur, MCP), tous
        # ensemble. Haut : le cache Next (revalidate) absorbe déjà l'essentiel.
        "anon_serveur": os.getenv("API_THROTTLE_ANON_SERVEUR", "6000/min"),
    },
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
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
