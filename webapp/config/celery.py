"""Application Celery du SaaS prepa.

Les jobs longs (génération personnalisée « cours → solution », génération à la demande)
tournent dans un worker séparé pour ne pas bloquer le web : le moteur `prepa` peut prendre
plusieurs minutes par corrigé.
"""

from __future__ import annotations

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("prepa")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
