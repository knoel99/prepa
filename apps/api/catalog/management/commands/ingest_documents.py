"""Ingestion des documents officiels — doctrine : non rehébergés sur le site.

Les sujets et rapports restent chez leur banque (`bellecopie.corpus.urls.urls_epreuve`).
Seules les copies IA (`ingest_catalog`) sont publiées ici. Cette commande ne traite
plus que d'éventuels documents globaux (programmes) si besoin futur.

Pour retirer d'anciens sujets/rapports déjà en base :

    python manage.py vider_documents_officiels

    python manage.py ingest_documents --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand

from catalog.models import Document


class Command(BaseCommand):
    help = "No-op : sujets/rapports non hébergés ; utilisez vider_documents_officiels pour purger."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--matiere", help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument("--annee", type=int, help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument(
            "--dry-run", action="store_true", help="n'écrit rien ; affiche le plan d'ingestion"
        )

    def handle(self, *args, **options) -> None:
        restants = Document.objects.filter(type__in=[Document.SUJET, Document.RAPPORT]).count()
        style = self.style.NOTICE if options["dry_run"] else self.style.WARNING
        self.stdout.write(
            style(
                "Sujets et rapports ne sont plus ingérés (liens vers la banque d'origine). "
                f"{restants} document(s) sujet/rapport encore en base "
                "→ lancez `vider_documents_officiels` pour les retirer."
            )
        )
