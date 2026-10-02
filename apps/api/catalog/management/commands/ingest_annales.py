"""Ingestion V1 des annales Maths A (X / X-ENS, filière MP).

Crée une `ExamContext` par année dont le manifeste connaît une URL de sujet, et
enregistre les URL officielles en base. La lecture API sert ensuite ces colonnes.

Ne télécharge rien. N'ingère pas les autres matières ni les banques hors prépa
scientifique. N'efface pas les lignes déjà présentes hors corpus.

    python manage.py ingest_annales
    python manage.py ingest_annales --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import ExamContext


class Command(BaseCommand):
    help = "Ingère le catalogue V1 Maths A (X / X-ENS) depuis le manifeste, sans téléchargement."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien ; affiche seulement les épreuves trouvées",
        )

    def handle(self, *args, **options) -> None:
        from bellecopie import config
        from bellecopie.corpus.index import ANNEE_MIN
        from bellecopie.corpus.index import slug as canonical_slug
        from bellecopie.corpus.urls import urls_epreuve
        from bellecopie.corpus.v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE

        annee_max = getattr(config, "ANNEE_MAX", 2026)
        crees = maj = ignores = 0

        for annee in range(ANNEE_MIN, annee_max + 1):
            sujet_url, rapport_url = urls_epreuve(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
            if not sujet_url:
                ignores += 1
                continue
            slug = canonical_slug(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
            if options["dry_run"]:
                self.stdout.write(f"  [dry] {slug} (rapport: {bool(rapport_url)})")
                continue
            with transaction.atomic():
                _, created = ExamContext.objects.update_or_create(
                    slug=slug,
                    defaults=dict(
                        concours=CONCOURS_CANONIQUE,
                        filiere=FILIERE,
                        matiere=MATIERE,
                        annee=annee,
                        has_sujet=True,
                        has_rapport=bool(rapport_url),
                        sujet_url=sujet_url,
                        rapport_url=rapport_url or "",
                    ),
                )
            crees += int(created)
            maj += int(not created)

        if options["dry_run"]:
            self.stdout.write(self.style.SUCCESS("Dry-run terminé."))
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Annales V1 ingérées : {crees} créée(s), {maj} mise(s) à jour, "
                f"{ignores} année(s) sans sujet."
            )
        )
