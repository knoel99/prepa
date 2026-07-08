"""Ingestion des annales : rend les sujets/rapports du corpus consultables sans copie.

`ingest_catalog` ne crée une `ExamContext` que si une copie a été générée. Or le
catalogue doit aussi lister les épreuves dont on a seulement le sujet (et le rapport)
sur disque, pour qu'on puisse *consulter le sujet* avant qu'une copie existe.

Cette commande énumère matières × années via l'index du moteur
(`bellecopie.corpus.index`), et upsert une `ExamContext` pour chaque épreuve dont le PDF
sujet est présent. Réexécutable ; n'écrase jamais une copie.

    python manage.py ingest_annales
    python manage.py ingest_annales --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import ExamContext

# Épreuves X-ENS MP couvertes par le corpus (noms d'affichage ; l'index normalise).
_CONCOURS, _FILIERE = "X-ENS", "MP"
_MATIERES = ["Maths A", "Maths B", "Physique", "Informatique A"]


class Command(BaseCommand):
    help = "Ingère les annales sur disque (sujets/rapports) dans le catalogue."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien ; affiche seulement les épreuves trouvées",
        )

    def handle(self, *args, **options) -> None:
        # Imports différés : dépendent du package moteur installé.
        from bellecopie import config
        from bellecopie.corpus.index import ANNEE_MIN, chemins_epreuve
        from bellecopie.corpus.index import slug as canonical_slug

        annee_max = getattr(config, "ANNEE_MAX", 2024)
        crees = maj = 0
        for matiere in _MATIERES:
            for annee in range(ANNEE_MIN, annee_max + 1):
                chemins = chemins_epreuve(matiere, annee)
                if not chemins.sujet.exists():
                    continue
                slug = canonical_slug(_CONCOURS, _FILIERE, matiere, annee)
                if options["dry_run"]:
                    self.stdout.write(f"  [dry] {slug} (rapport: {chemins.rapport.exists()})")
                    continue
                with transaction.atomic():
                    _, created = ExamContext.objects.update_or_create(
                        slug=slug,
                        defaults=dict(
                            concours=_CONCOURS,
                            filiere=_FILIERE,
                            matiere=matiere,
                            annee=annee,
                            has_sujet=True,
                            has_rapport=chemins.rapport.exists(),
                        ),
                    )
                crees += int(created)
                maj += int(not created)

        if options["dry_run"]:
            return
        self.stdout.write(
            self.style.SUCCESS(f"Annales ingérées : {crees} créée(s), {maj} mise(s) à jour.")
        )
