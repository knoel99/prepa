"""Pose le rôle Postgres du process web et son mot de passe, lu hors du dépôt."""

from __future__ import annotations

import os

from django.core.management.base import BaseCommand, CommandError
from django.db import connection

from catalog.postgres import appliquer, poser_mot_de_passe


class Command(BaseCommand):
    help = "Crée ou réaligne bellecopie_runtime, puis pose son mot de passe depuis l'environnement."

    def handle(self, *args, **options):
        if connection.vendor != "postgresql":
            raise CommandError("Cette commande exige Postgres (DATABASE_URL).")
        secret = os.environ.get("BELLECOPIE_ROLE_RUNTIME_PASSWORD") or ""
        if not secret:
            raise CommandError(
                "Définir BELLECOPIE_ROLE_RUNTIME_PASSWORD dans l'environnement, pas dans le dépôt."
            )
        if not appliquer(connection):
            raise CommandError(
                "CREATE ROLE refusé. Relancer avec le propriétaire de la base, "
                "pas avec bellecopie_runtime."
            )
        try:
            poser_mot_de_passe(connection, secret)
        except ValueError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(
            self.style.SUCCESS(
                "Rôle bellecopie_runtime à jour. Aucun mot de passe n'a été affiché."
            )
        )
