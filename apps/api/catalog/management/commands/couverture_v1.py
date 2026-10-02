"""Affiche le relevé de couverture Maths A (X / X-ENS).

python manage.py couverture_v1
python manage.py couverture_v1 --ecrire
"""

from __future__ import annotations

from pathlib import Path

from django.core.management.base import BaseCommand

from bellecopie import config
from bellecopie.corpus.couverture import lignes_maths_a, markdown_couverture


class Command(BaseCommand):
    help = "Relevé de couverture V1 : Maths A, X / X-ENS (manifeste, PDF locaux, corrigés)."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--ecrire",
            action="store_true",
            help="écrit le relevé dans docs/COUVERTURE-V1.md",
        )

    def handle(self, *args, **options) -> None:
        texte = markdown_couverture(lignes_maths_a())
        self.stdout.write(texte)
        if options["ecrire"]:
            destination = config.DOCS_DIR / "COUVERTURE-V1.md"
            Path(destination).write_text(texte, encoding="utf-8")
            self.stdout.write(self.style.SUCCESS(f"Écrit : {destination}"))
