"""Configuration Django du site de consultation La Belle Copie.

Lecture intégrale par variables d'environnement (12-factor), avec des replis sûrs pour
le développement local (SQLite, SECRET_KEY de dev). En production sur Render, fournir
DATABASE_URL, DJANGO_SECRET_KEY et DJANGO_ALLOWED_HOSTS.
"""

from __future__ import annotations

import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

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


DEBUG = _env_bool("DJANGO_DEBUG", default=True)
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-insecure-key-change-in-prod" if DEBUG else "")
if not SECRET_KEY:
    raise ImproperlyConfigured("DJANGO_SECRET_KEY est obligatoire hors mode DEBUG.")
ALLOWED_HOSTS = [h for h in os.getenv("DJANGO_ALLOWED_HOSTS", "*").split(",") if h]
_csrf_env = [o for o in os.getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if o]
# Front Next.js (proxy /api) : origine du navigateur en dev et en prod.
CSRF_TRUSTED_ORIGINS = _csrf_env or (
    ["http://localhost:3000", "http://127.0.0.1:3000"] if DEBUG else []
)
SESSION_COOKIE_SAMESITE = "Lax"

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
]

MIDDLEWARE = [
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
DATABASES = {
    "default": dj_database_url.config(
        default=os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'db.sqlite3'}"),
        conn_max_age=600,
    )
}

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

# Documents hors base (PDF / Markdown). Défaut : disque local, aucun secret R2 requis.
# Contrat : docs/LOCAL-DOCS-R2.md. `fichier_pdf` n'est pas lu.
DOCUMENT_STORAGE = (os.getenv("DOCUMENT_STORAGE") or "local").strip().lower()
if DOCUMENT_STORAGE not in {"local", "r2"}:
    raise ImproperlyConfigured("DOCUMENT_STORAGE doit valoir « local » ou « r2 ».")
BELLECOPIE_DOCUMENTS_DIR = _chemin_documents()
R2_BUCKET = (os.getenv("R2_BUCKET") or "").strip()
R2_ENDPOINT_URL = (os.getenv("R2_ENDPOINT_URL") or "").strip()
R2_ACCESS_KEY_ID = (os.getenv("R2_ACCESS_KEY_ID") or "").strip()
R2_SECRET_ACCESS_KEY = (os.getenv("R2_SECRET_ACCESS_KEY") or "").strip()
R2_PRESIGN_TTL_SECONDS = _env_int("R2_PRESIGN_TTL_SECONDS", 3600, minimum=1, maximum=604800)

# Le site est un pur service de consultation : API en lecture seule, publique,
# sans authentification. Le rythme est borné pour protéger le plan Render starter.
# Plafond généreux : en SSR, toutes les requêtes du front partagent l'IP du serveur Next.
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 100,  # miroir : apps/web/src/app/page.tsx (test catalog.tests.PageSizeTests)
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {"anon": os.getenv("API_THROTTLE_ANON", "600/min")},
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# Schéma OpenAPI + Swagger UI (drf-spectacular) : introspection des vues DRF.
SPECTACULAR_SETTINGS = {
    "TITLE": "La Belle Copie — API catalogue",
    "DESCRIPTION": (
        "API publique en lecture seule, corpus V1 (Maths A, X / X-ENS, filière MP) : "
        "catalogue, détail, liens officiels sujet/rapport, corrigés hébergés, "
        "documents fichiers (disque local ou Cloudflare R2)."
    ),
    "VERSION": "1.0.0",
}

# Sécurité en prod (derrière le proxy TLS de Render).
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # HSTS prudent (1 h) : tout passe déjà en TLS chez Render. Monter la durée
    # (et inclure les sous-domaines) une fois le domaine définitif stabilisé.
    SECURE_HSTS_SECONDS = int(os.getenv("DJANGO_HSTS_SECONDS", "3600"))
