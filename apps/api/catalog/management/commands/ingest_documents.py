"""Ingestion des documents officiels (sujets, rapports) : du disque vers la base.

Deuxième pont de la pipeline d'alimentation, après `ingest_catalog` (copies) :
pour chaque épreuve du catalogue, résout les PDF sujet/rapport via l'index du moteur
(`bellecopie.corpus.index.chemins_epreuve`), lit le `.md` jumeau s'il existe (sortie de
`bellecopie convert`, mémoïsée à côté du PDF), et upsert `catalog.Document`.

Le site ne dépend ensuite plus du filesystem : PDF et Markdown sont servis depuis
Postgres. Réexécutable sans doublon (un même (épreuve, type) est mis à jour).

    python manage.py ingest_documents                     # toutes les épreuves en base
    python manage.py ingest_documents --matiere "Maths A" --annee 2022
    python manage.py ingest_documents --dry-run
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Document, ExamContext

# Garde-fous de taille : Postgres basic-256mb n'est pas un object storage.
_AVERTIR_OCTETS = 5 * 1024 * 1024
_REFUSER_OCTETS = 10 * 1024 * 1024


class Command(BaseCommand):
    help = "Ingère les PDF (et Markdown jumeaux) des sujets et rapports dans la base."

    def add_arguments(self, parser) -> None:
        parser.add_argument("--matiere", help="ne traiter qu'une matière (ex. « Maths A »)")
        parser.add_argument("--annee", type=int, help="ne traiter qu'une année")
        parser.add_argument(
            "--dry-run", action="store_true", help="n'écrit rien ; affiche le plan d'ingestion"
        )

    def handle(self, *args, **options) -> None:
        epreuves = ExamContext.objects.all()
        if options["matiere"]:
            epreuves = epreuves.filter(matiere__iexact=options["matiere"])
        if options["annee"]:
            epreuves = epreuves.filter(annee=options["annee"])

        from bellecopie.corpus.index import chemins_epreuve  # dépend du package moteur installé

        crees = maj = ignores = 0
        for ep in epreuves:
            try:
                chemins = chemins_epreuve(ep.matiere, ep.annee)
            except ValueError:
                self.stderr.write(f"  [skip] {ep.slug} : matière hors index du corpus")
                ignores += 1
                continue

            cibles = ((Document.SUJET, chemins.sujet), (Document.RAPPORT, chemins.rapport))
            for type_doc, pdf in cibles:
                resultat = self._ingester(ep, type_doc, pdf, dry_run=options["dry_run"])
                if resultat == "cree":
                    crees += 1
                elif resultat == "maj":
                    maj += 1
                else:
                    ignores += resultat == "skip"

            if not options["dry_run"]:
                # Vérité de la base : les drapeaux suivent les documents réellement ingérés.
                ep.has_sujet = ep.documents.filter(type=Document.SUJET).exists() or ep.has_sujet
                ep.has_rapport = (
                    ep.documents.filter(type=Document.RAPPORT).exists() or ep.has_rapport
                )
                ep.save(update_fields=["has_sujet", "has_rapport", "updated_at"])

        style = self.style.SUCCESS if not options["dry_run"] else self.style.NOTICE
        self.stdout.write(
            style(f"Documents : {crees} créé(s), {maj} mis à jour, {ignores} ignoré(s).")
        )

    def _ingester(self, ep: ExamContext, type_doc: str, pdf: Path, *, dry_run: bool) -> str:
        """Ingère un PDF (et son .md jumeau) pour une épreuve. Renvoie cree/maj/skip/absent."""
        markdown = ""
        md = pdf.with_suffix(".md")
        if md.exists():
            markdown = md.read_text(encoding="utf-8", errors="replace")

        if not pdf.exists() and not markdown:
            return "absent"

        octets = b""
        if pdf.exists():
            taille = pdf.stat().st_size
            if taille > _REFUSER_OCTETS:
                self.stderr.write(
                    f"  [skip] {pdf.name} : {taille // 1_048_576} Mo > 10 Mo (hors budget base)"
                )
                return "skip"
            if taille > _AVERTIR_OCTETS:
                self.stderr.write(f"  [attention] {pdf.name} : {taille // 1_048_576} Mo (> 5 Mo)")
            octets = pdf.read_bytes()

        if dry_run:
            md_txt = f" + md ({len(markdown)} c.)" if markdown else ""
            self.stdout.write(f"  [dry] {ep.slug} / {type_doc} ← {pdf.name}{md_txt}")
            return "dry"

        with transaction.atomic():
            _, created = Document.objects.update_or_create(
                epreuve=ep,
                type=type_doc,
                defaults=dict(
                    nom=pdf.name,
                    fichier_pdf=octets or None,
                    contenu_markdown=markdown,
                    taille=len(octets),
                    sha256=hashlib.sha256(octets).hexdigest() if octets else "",
                ),
            )
        return "cree" if created else "maj"
