"""Projet Django du SaaS prepa.

Expose l'application Celery au démarrage pour que les tâches partagées (`@shared_task`)
soient enregistrées dès l'import du projet (worker de génération à la demande).
"""

from __future__ import annotations

from .celery import app as celery_app

__all__ = ["celery_app"]
