"""Point d'entrée WSGI."""

from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_wsgi_application()

# Après le chargement Django : un superuser Postgres ne sert pas le site.
from catalog.postgres import refuser_superuser_runtime  # noqa: E402

refuser_superuser_runtime()

# gunicorn `--preload` charge ce module dans le maître, avant le fork des workers : une
# connexion ouverte ici (la garde ci-dessus interroge Postgres) serait partagée par eux.
# On la ferme ; chaque worker ouvre la sienne à sa première requête.
from django.db import connections  # noqa: E402

connections.close_all()
