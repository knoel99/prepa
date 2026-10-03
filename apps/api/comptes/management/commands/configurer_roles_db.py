"""Pose les deux rôles Postgres et leurs mots de passe, lus hors du dépôt."""

from __future__ import annotations

import os

from django.core.management.base import BaseCommand, CommandError
from django.db import connection

from comptes.postgres import appliquer, poser_mots_de_passe


class Command(BaseCommand):
    help = (
        "Crée ou réaligne bellecopie_runtime et bellecopie_lecture, "
        "puis pose leurs mots de passe depuis l'environnement."
    )

    def handle(self, *args, **options):
        if connection.vendor != "postgresql":
            raise CommandError("Cette commande exige Postgres (DATABASE_URL).")
        runtime = os.environ.get("BELLECOPIE_ROLE_RUNTIME_PASSWORD") or ""
        lecture = os.environ.get("BELLECOPIE_ROLE_LECTURE_PASSWORD") or ""
        if not runtime or not lecture:
            raise CommandError(
                "Définir BELLECOPIE_ROLE_RUNTIME_PASSWORD et "
                "BELLECOPIE_ROLE_LECTURE_PASSWORD dans l'environnement, pas dans le dépôt."
            )
        if not appliquer(connection):
            raise CommandError(
                "CREATE ROLE refusé. Relancer avec le propriétaire de la base, "
                "pas avec bellecopie_runtime."
            )
        try:
            poser_mots_de_passe(connection, runtime, lecture)
        except ValueError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(
            self.style.SUCCESS(
                "Rôles bellecopie_runtime et bellecopie_lecture à jour. "
                "Aucun mot de passe n'a été affiché."
            )
        )
