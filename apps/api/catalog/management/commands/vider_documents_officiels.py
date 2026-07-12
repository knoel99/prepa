"""Supprime de la base les sujets et rapports rehébergés (PDF + Markdown).

Seuls les corrigés IA (`GeneratedCopy`) restent sur le site ; sujet et rapport
pointent vers la banque d'origine (`bellecopie.corpus.urls.urls_epreuve`).

    python manage.py vider_documents_officiels
    python manage.py vider_documents_officiels --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand

from catalog.models import Document


class Command(BaseCommand):
    help = "Vide les documents sujet/rapport de la base (non rehébergés sur le site)."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="affiche le nombre de lignes sans supprimer",
        )

    def handle(self, *args, **options) -> None:
        qs = Document.objects.filter(type__in=[Document.SUJET, Document.RAPPORT])
        nb = qs.count()
        if options["dry_run"]:
            self.stdout.write(f"[dry] {nb} document(s) sujet/rapport à supprimer.")
            return
        qs.delete()
        self.stdout.write(self.style.SUCCESS(f"Documents officiels retirés : {nb} supprimé(s)."))
