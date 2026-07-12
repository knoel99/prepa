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

# Corpus X-ENS MP : fichiers locaux (noms d'affichage ; l'index normalise). Les banques
# externes (HEC/ECG…) viennent en plus, par métadonnées (cf. bellecopie.corpus.banques).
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
        from bellecopie.corpus.banques import BANQUES_EXTERNES
        from bellecopie.corpus.index import ANNEE_MIN, chemins_epreuve
        from bellecopie.corpus.index import slug as canonical_slug
        from bellecopie.corpus.urls import urls_epreuve

        annee_max = getattr(config, "ANNEE_MAX", 2024)
        crees = maj = 0

        def upsert(concours, filiere, matiere, annee, has_sujet, has_rapport) -> None:
            nonlocal crees, maj
            slug = canonical_slug(concours, filiere, matiere, annee)
            if options["dry_run"]:
                self.stdout.write(f"  [dry] {slug} (rapport: {has_rapport})")
                return
            with transaction.atomic():
                _, created = ExamContext.objects.update_or_create(
                    slug=slug,
                    defaults=dict(
                        concours=concours,
                        filiere=filiere,
                        matiere=matiere,
                        annee=annee,
                        has_sujet=has_sujet,
                        has_rapport=has_rapport,
                    ),
                )
            crees += int(created)
            maj += int(not created)

        # 1. Corpus X / X-ENS : présence déduite des URLs officielles du manifeste.
        for matiere in _MATIERES:
            for annee in range(ANNEE_MIN, annee_max + 1):
                sujet_url, rapport_url = urls_epreuve(_CONCOURS, _FILIERE, matiere, annee)
                if not sujet_url:
                    continue
                upsert(_CONCOURS, _FILIERE, matiere, annee, True, bool(rapport_url))

        # 2. Banques externes (HEC/ECG…) : fiches par métadonnées, liens vers la banque.
        for ep in BANQUES_EXTERNES:
            upsert(
                ep.concours,
                ep.filiere,
                ep.matiere,
                ep.annee,
                bool(ep.sujet_url),
                bool(ep.rapport_url),
            )

        if options["dry_run"]:
            return
        self.stdout.write(
            self.style.SUCCESS(f"Annales ingérées : {crees} créée(s), {maj} mise(s) à jour.")
        )
