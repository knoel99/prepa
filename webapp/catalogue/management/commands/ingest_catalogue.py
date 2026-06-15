"""Ingestion du catalogue : pousse les corrigés pré-générés hors-ligne en base.

Pont entre le moteur (fichiers `data/generated/corriges/`) et le SaaS (Postgres). Lit les
métadonnées jumelles `corrige_<slug>_<provider>.meta.json` écrites par
`prepa.generation.corrige._ecrire_meta`, rapproche chaque corrigé de son épreuve via le
`slug` canonique (`prepa.corpus.index.slug`), et upsert `Epreuve` + `Corrige`.

Réexécutable : un même (épreuve, provider) est mis à jour, pas dupliqué.

    python manage.py ingest_catalogue                 # depuis prepa.config.CORRIGES_DIR
    python manage.py ingest_catalogue --dir /chemin   # répertoire explicite
    python manage.py ingest_catalogue --dry-run       # n'écrit rien, affiche le plan
"""

from __future__ import annotations

import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalogue.models import Corrige, Epreuve


class Command(BaseCommand):
    help = "Ingère les corrigés pré-générés (data/generated/corriges) dans le catalogue."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dir", type=Path, default=None,
            help="répertoire des corrigés (défaut : prepa.config.CORRIGES_DIR)",
        )
        parser.add_argument(
            "--dry-run", action="store_true",
            help="n'écrit rien en base ; affiche seulement ce qui serait ingéré",
        )

    def handle(self, *args, **options) -> None:
        repertoire: Path | None = options["dir"]
        if repertoire is None:
            from prepa import config  # import différé : dépend du package moteur installé
            repertoire = config.CORRIGES_DIR
        if not repertoire.exists():
            raise CommandError(f"Répertoire introuvable : {repertoire}")

        from prepa.corpus.index import slug as canonical_slug

        metas = sorted(repertoire.glob("corrige_*.meta.json"))
        if not metas:
            self.stdout.write(self.style.WARNING(f"Aucun .meta.json dans {repertoire}"))
            return

        crees = maj = ignores = 0
        for meta_path in metas:
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                ep = meta["epreuve"]
                sorties = meta["sorties"]
                modele = meta.get("modele", {})
            except (json.JSONDecodeError, KeyError) as exc:
                self.stderr.write(f"  [skip] {meta_path.name} : méta illisible ({exc})")
                ignores += 1
                continue

            corrige_path = repertoire / sorties["corrige"]
            if not corrige_path.exists():
                self.stderr.write(f"  [skip] corrigé absent : {corrige_path.name}")
                ignores += 1
                continue
            contenu = corrige_path.read_text(encoding="utf-8")

            audit_name = sorties.get("audit")
            analyse = ""
            if audit_name and (repertoire / audit_name).exists():
                analyse = (repertoire / audit_name).read_text(encoding="utf-8")

            slug = canonical_slug(ep["concours"], ep["filiere"], ep["matiere"], ep["annee"])
            provider = modele.get("provider", "opus")

            if options["dry_run"]:
                self.stdout.write(f"  [dry] {slug} / {provider} ({len(contenu)} c.)")
                continue

            with transaction.atomic():
                epreuve, _ = Epreuve.objects.update_or_create(
                    slug=slug,
                    defaults=dict(
                        concours=ep["concours"], filiere=ep["filiere"],
                        matiere=ep["matiere"], annee=ep["annee"],
                        has_sujet=True, has_rapport=bool(audit_name),
                    ),
                )
                _, created = Corrige.objects.update_or_create(
                    epreuve=epreuve, provider=provider,
                    defaults=dict(
                        model=modele.get("model", ""),
                        contenu=contenu, analyse=analyse, meta=meta,
                        cout_usd=meta.get("cout_usd"),
                    ),
                )
            crees += int(created)
            maj += int(not created)

        if options["dry_run"]:
            self.stdout.write(self.style.SUCCESS(f"Dry-run : {len(metas)} méta(s) examinée(s)."))
            return
        self.stdout.write(self.style.SUCCESS(
            f"Ingestion terminée : {crees} créé(s), {maj} mis à jour, {ignores} ignoré(s)."
        ))
