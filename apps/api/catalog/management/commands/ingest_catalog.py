"""Ingestion du catalogue : pousse les copies IA pré-générées hors-ligne en base.

Pont entre le moteur (fichiers `data/generated/copies/`) et le SaaS (Postgres). Lit les
métadonnées jumelles `copie_<slug>_<provider>.meta.json` (et l'ancien préfixe
`corrige_…` pour rétro-compatibilité) au format du contrat `bellecopie.generation.meta`,
rapproche chaque copie de son épreuve via le `slug` canonique (`bellecopie.corpus.index.slug`),
et upsert `ExamContext` + `GeneratedCopy`.

Réexécutable : un même (épreuve, provider) est mis à jour, pas dupliqué.

    python manage.py ingest_catalog                 # depuis bellecopie.config.COPIES_DIR
    python manage.py ingest_catalog --dir /chemin   # répertoire explicite
    python manage.py ingest_catalog --dry-run       # n'écrit rien, affiche le plan
"""

from __future__ import annotations

import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.corpus_v1 import urls_officielles
from catalog.models import ExamContext, GeneratedCopy


class Command(BaseCommand):
    help = "Ingère les copies IA pré-générées (data/generated/copies) dans le catalogue."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dir",
            type=Path,
            default=None,
            help="répertoire des copies (défaut : bellecopie.config.COPIES_DIR)",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien en base ; affiche seulement ce qui serait ingéré",
        )

    def handle(self, *args, **options) -> None:
        repertoire: Path | None = options["dir"]
        if repertoire is None:
            from bellecopie import config  # import différé : dépend du package moteur installé

            repertoire = config.COPIES_DIR
        if not repertoire.exists():
            raise CommandError(f"Répertoire introuvable : {repertoire}")

        from bellecopie.corpus.index import slug as canonical_slug
        from bellecopie.generation.meta import PREFIXES, lire_meta

        # Préfixes courant + legacy définis par le contrat du format, sans doublon.
        metas, vus = [], set()
        for pfx in PREFIXES:
            for p in sorted(repertoire.glob(f"{pfx}*.meta.json")):
                if p.name not in vus:
                    vus.add(p.name)
                    metas.append(p)
        if not metas:
            self.stdout.write(self.style.WARNING(f"Aucun .meta.json dans {repertoire}"))
            return

        crees = maj = ignores = 0
        for meta_path in metas:
            try:
                meta = lire_meta(meta_path)  # normalise les variantes legacy du format
                ep = meta["epreuve"]
                sorties = meta["sorties"]
                modele = meta.get("modele", {})
            except (json.JSONDecodeError, KeyError) as exc:
                self.stderr.write(f"  [skip] {meta_path.name} : méta illisible ({exc})")
                ignores += 1
                continue

            copie_nom = sorties.get("copie")
            copie_path = repertoire / copie_nom if copie_nom else None
            if not copie_path or not copie_path.exists():
                self.stderr.write(f"  [skip] copie absente : {copie_nom}")
                ignores += 1
                continue
            contenu = copie_path.read_text(encoding="utf-8")

            audit_name = sorties.get("audit")
            analyse = ""
            if audit_name and (repertoire / audit_name).exists():
                analyse = (repertoire / audit_name).read_text(encoding="utf-8")

            # Corrigé ssi le rapport du jury a été injecté (normalisé par lire_meta).
            avec_rapport = meta["est_corrige"]

            slug = canonical_slug(ep["concours"], ep["filiere"], ep["matiere"], ep["annee"])
            provider = modele.get("provider", "opus")
            sujet_url, rapport_url = urls_officielles(
                ep["concours"], ep["filiere"], ep["matiere"], ep["annee"]
            )

            if options["dry_run"]:
                kind = "corrigé" if avec_rapport else "copie IA"
                self.stdout.write(f"  [dry] {slug} / {provider} [{kind}] ({len(contenu)} c.)")
                continue

            with transaction.atomic():
                epreuve, _ = ExamContext.objects.update_or_create(
                    slug=slug,
                    defaults=dict(
                        concours=ep["concours"],
                        filiere=ep["filiere"],
                        matiere=ep["matiere"],
                        annee=ep["annee"],
                        has_sujet=bool(sujet_url),
                        has_rapport=bool(rapport_url),
                        sujet_url=sujet_url,
                        rapport_url=rapport_url,
                    ),
                )
                _, created = GeneratedCopy.objects.update_or_create(
                    epreuve=epreuve,
                    provider=provider,
                    defaults=dict(
                        model=modele.get("model", ""),
                        contenu=contenu,
                        analyse=analyse,
                        meta=meta,
                        avec_rapport_jury=avec_rapport,
                        cout_usd=meta.get("cout_usd"),
                    ),
                )
            crees += int(created)
            maj += int(not created)

        if options["dry_run"]:
            self.stdout.write(self.style.SUCCESS(f"Dry-run : {len(metas)} méta(s) examinée(s)."))
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Ingestion terminée : {crees} créé(s), {maj} mis à jour, {ignores} ignoré(s)."
            )
        )
