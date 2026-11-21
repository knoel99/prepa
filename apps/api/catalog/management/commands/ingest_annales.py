"""Ingestion des annales dans ``ExamContext``, sans téléchargement.

Manifeste Maths A (X / X-ENS, filière MP) et ses URL de banque, **puis** une fiche
par épreuve du registre (``corpus.banques``) et par filière, créée si elle manque,
sans URL en base (l'API les lit dans le registre) : ``catalog.fiches_registre``.
Une fiche existante n'est pas touchée. ``--dry-run`` affiche le plan et n'écrit rien.

    python manage.py ingest_annales
    python manage.py ingest_annales --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import ExamContext


class Command(BaseCommand):
    help = "Ingère les ExamContext du manifeste Maths A et du registre. Sans téléchargement."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien ; affiche seulement le plan",
        )

    def handle(self, *args, **options) -> None:
        self._ingerer_manifeste(options["dry_run"])
        self._ingerer_registre(options["dry_run"])

    def _ingerer_registre(self, dry_run: bool) -> None:
        from catalog.fiches_registre import creer_fiches_registre

        bilan = creer_fiches_registre(dry_run=dry_run)
        if dry_run:
            for slug in bilan.creees:
                self.stdout.write(f"  [dry] créer {slug}")
            self.stdout.write(
                self.style.SUCCESS(
                    f"Registre (dry-run) : {len(bilan.creees)} fiche(s) à créer, "
                    f"{bilan.existantes} déjà en base, sur {bilan.attendues}. Rien n'a été écrit."
                )
            )
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Registre : {len(bilan.creees)} fiche(s) créée(s), "
                f"{bilan.existantes} déjà en base, sur {bilan.attendues}."
            )
        )

    def _ingerer_manifeste(self, dry_run: bool) -> None:
        from bellecopie import config
        from bellecopie.corpus.index import ANNEE_MIN
        from bellecopie.corpus.index import slug as canonical_slug
        from bellecopie.corpus.urls import urls_epreuve
        from bellecopie.corpus.v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE

        annee_max = config.ANNEE_MAX
        crees = maj = ignores = 0

        for annee in range(ANNEE_MIN, annee_max + 1):
            sujet_url, rapport_url = urls_epreuve(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
            if not sujet_url:
                ignores += 1
                continue
            slug = canonical_slug(CONCOURS_CANONIQUE, FILIERE, MATIERE, annee)
            if dry_run:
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

        if dry_run:
            self.stdout.write(self.style.SUCCESS("Dry-run terminé. Rien n'a été écrit."))
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Annales V1 ingérées : {crees} créée(s), {maj} mise(s) à jour, "
                f"{ignores} année(s) sans sujet."
            )
        )
