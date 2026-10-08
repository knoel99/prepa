"""Point d'entrée WSGI."""

from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()

# Après le chargement Django : un superuser Postgres ne sert pas le site.
from comptes.garde import refuser_superuser_runtime  # noqa: E402

refuser_superuser_runtime()

# gunicorn seulement : manage.py (build, migrate) ne charge pas ce module.
# Le fil relance l'alignement R2 ; le verrou Postgres écarte les autres workers.
# Le premier passage est différé (DELAI_PREMIER_PASSAGE) : pas d'import boto3
# tant que le worker n'a pas répondu à /healthz. Pas de --preload : ce fil
# doit naître dans le worker, pas dans le maître avant le fork.
from catalog.sync_periodique import demarrer_sync_periodique  # noqa: E402

demarrer_sync_periodique()
