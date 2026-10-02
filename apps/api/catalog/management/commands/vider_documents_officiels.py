"""No-op : la table des documents officiels n'existe plus.

La migration `0004_suppression_document` a supprimé `catalogue_document`
(PDF BinaryField + Markdown OCR). Sujet et rapport pointent vers la banque
(`sujet_url` / `rapport_url`) ; les copies restent dans `GeneratedCopy`.

    python manage.py vider_documents_officiels
    python manage.py vider_documents_officiels --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "No-op : la table catalogue_document a déjà été supprimée (migration 0004)."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien (la commande n'écrit jamais)",
        )

    def handle(self, *args, **options) -> None:
        self.stdout.write(
            self.style.NOTICE(
                "Rien à vider : le modèle Document a été retiré. "
                "Les copies IA (GeneratedCopy) et les URL banque sont inchangées."
            )
        )
