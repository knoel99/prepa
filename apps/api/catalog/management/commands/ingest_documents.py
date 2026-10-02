"""Fichiers hors base : ne réintroduit pas le modèle Document.

Sans ``--r2``, la commande n'écrit ni en base ni sur R2 (compatibilité de
``make pipeline``). Avec ``--r2``, elle délègue à ``sync_docs_to_r2 --canonique`` :
les PDF et Markdown du corpus local partent vers Cloudflare R2 sous les clés
``annales/<slug>/…`` et ``copies/<slug>.…``. Le Markdown des copies en base
reste l'affaire d'``ingest_catalog`` ; les URL de banque, d'``ingest_annales``.

    python manage.py ingest_documents
    python manage.py ingest_documents --r2 --dry-run
    python manage.py ingest_documents --r2
"""

from __future__ import annotations

from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        "N'écrit aucun blob en base. --r2 envoie le corpus local vers R2 "
        "(sync_docs_to_r2 --canonique)."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument("--matiere", help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument("--annee", type=int, help="(ignoré — rétro-compatibilité CLI)")
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="avec --r2 : liste les clés sans session R2 ; sinon n'écrit rien",
        )
        parser.add_argument(
            "--r2",
            action="store_true",
            help="envoie les documents locaux vers R2 (clés canoniques)",
        )

    def handle(self, *args, **options) -> None:
        if options["r2"]:
            argv = ["--canonique"]
            if options["dry_run"]:
                argv.append("--dry-run")
            call_command("sync_docs_to_r2", *argv)
            return
        self.stdout.write(
            self.style.NOTICE(
                "ingest_documents n'écrit rien en base (le modèle Document a été retiré). "
                "Métadonnées : ingest_annales. Markdown des copies : ingest_catalog. "
                "Blobs R2 : ingest_documents --r2, ou make pipeline-r2."
            )
        )
