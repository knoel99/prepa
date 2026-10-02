"""Commande conservée pour `make pipeline` — elle n'écrit plus rien.

Les sujets et rapports restent chez leur banque (`ExamContext.sujet_url` /
`rapport_url`). Le Markdown publié est celui des copies (`ingest_catalog`).
La table `catalogue_document` a été supprimée par la migration
`0004_suppression_document`.

    python manage.py ingest_documents
    python manage.py ingest_documents --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        "No-op : le modèle Document (PDF en base) a été retiré. "
        "Les URL banque et le Markdown des copies passent par ingest_annales / ingest_catalog."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument("--matiere", help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument("--annee", type=int, help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument(
            "--dry-run", action="store_true", help="n'écrit rien (la commande n'écrit jamais)"
        )

    def handle(self, *args, **options) -> None:
        self.stdout.write(
            self.style.NOTICE(
                "ingest_documents est un no-op : aucun PDF n'est stocké en base. "
                "URL officielles : ingest_annales. Markdown des copies : ingest_catalog."
            )
        )
