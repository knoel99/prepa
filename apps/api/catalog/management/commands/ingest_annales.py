"""Ingestion des annales dans ``ExamContext``.

Deux modes, le même ``update_or_create`` idempotent, aucun téléchargement :

* sans ``--dir`` — manifeste Maths A (X / X-ENS, filière MP) et ses URL de banque,
  **puis** une fiche par épreuve du registre (``corpus.banques``) et par filière, créée si
  elle manque, sans URL en base (l'API les lit dans le registre) :
  ``catalog.fiches_registre``. Une fiche existante n'est pas touchée. C'est le défaut, pour
  que les fiches du registre ne dépendent pas du ``buildCommand`` de ``render.yaml`` (un
  Blueprint non resynchronisé garde l'ancienne commande, ``ingest_annales`` sans option).
  ``--registre`` reste accepté (sans effet) ; ``--sans-registre`` = manifeste seul.
* ``--dir`` — dossiers ``<concours>_<filiere>_<matiere>_<YYYY>`` d'une racine locale.
  ``has_sujet`` / ``has_rapport`` suivent les fichiers présents. Les URL déjà en
  base ne sont pas effacées. ``x-ens_mp_maths_<année>`` met à jour le slug
  canonique ``x-ens_mp_maths-a_<année>`` (libellé Maths A).

``--dry-run`` affiche le plan et n'écrit rien.

    python manage.py ingest_annales
    python manage.py ingest_annales --dry-run
    python manage.py ingest_annales --sans-registre
    python manage.py ingest_annales --dir data/sources/annales --dry-run
"""

from __future__ import annotations

from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.models import ExamContext


class Command(BaseCommand):
    help = (
        "Ingère des ExamContext : manifeste Maths A par défaut, "
        "ou dossiers locaux avec --dir. Sans téléchargement."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dir",
            type=Path,
            default=None,
            help=(
                "racine de dossiers <concours>_<filiere>_<matiere>_<année> ; "
                "sans cette option, seul le manifeste Maths A est lu"
            ),
        )
        parser.add_argument(
            "--registre",
            action="store_true",
            help=(
                "sans effet (compatibilité) : le registre est désormais ingéré par défaut ; "
                "incompatible avec --dir"
            ),
        )
        parser.add_argument(
            "--sans-registre",
            action="store_true",
            help=(
                "manifeste Maths A seul, sans créer les fiches du registre "
                "(ancien comportement par défaut)"
            ),
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien ; affiche seulement le plan",
        )

    def handle(self, *args, **options) -> None:
        racine: Path | None = options["dir"]
        if racine is not None:
            if options["registre"]:
                raise CommandError("--registre ne se combine pas avec --dir")
            self._ingerer_dossiers(racine, options["dry_run"])
            return
        if options["registre"] and options["sans_registre"]:
            raise CommandError("--registre et --sans-registre s'excluent")
        self._ingerer_manifeste(options["dry_run"])
        if not options["sans_registre"]:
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

        annee_max = getattr(config, "ANNEE_MAX", 2026)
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

    def _ingerer_dossiers(self, racine: Path, dry_run: bool) -> None:
        from catalog.annales_dossiers import planifier

        if not racine.is_dir():
            raise CommandError(f"Répertoire introuvable : {racine}")

        lignes, ignores = planifier(racine)
        if dry_run:
            for ligne in lignes:
                drapeaux = (
                    f"sujet={'oui' if ligne.has_sujet else 'non'}, "
                    f"rapport={'oui' if ligne.has_rapport else 'non'}"
                )
                self.stdout.write(
                    f"  [dry] {ligne.slug} — {ligne.concours} {ligne.filiere} "
                    f"{ligne.matiere} {ligne.annee} — {drapeaux} — {', '.join(ligne.dossiers)}"
                )
            for nom in ignores:
                self.stdout.write(f"  [skip] {nom}")
            self.stdout.write(
                self.style.SUCCESS(
                    f"Dry-run terminé : {len(lignes)} épreuve(s), {len(ignores)} ignorée(s). "
                    "Rien n'a été écrit."
                )
            )
            return

        crees = maj = 0
        for ligne in lignes:
            with transaction.atomic():
                _, created = ExamContext.objects.update_or_create(
                    slug=ligne.slug,
                    defaults=dict(
                        concours=ligne.concours,
                        filiere=ligne.filiere,
                        matiere=ligne.matiere,
                        annee=ligne.annee,
                        has_sujet=ligne.has_sujet,
                        has_rapport=ligne.has_rapport,
                    ),
                )
            crees += int(created)
            maj += int(not created)
        self.stdout.write(
            self.style.SUCCESS(
                f"Annales (dossiers) ingérées : {crees} créée(s), {maj} mise(s) à jour, "
                f"{len(ignores)} ignorée(s)."
            )
        )
