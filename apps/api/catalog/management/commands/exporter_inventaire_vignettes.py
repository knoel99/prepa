"""Exporte toutes les fiches et les sources de sujet pour la génération des vignettes."""

from __future__ import annotations

import json

from django.core.management.base import BaseCommand

from catalog.fiches import document_disponible, url_officielle
from catalog.models import ExamContext
from catalog.presence import cles_publiees, presence_de


class Command(BaseCommand):
    help = "Écrit l’inventaire des sujets sur la sortie standard, en lecture seule."

    def handle(self, *args, **options) -> None:
        epreuves = list(
            ExamContext.objects.only(
                "slug",
                "concours",
                "filiere",
                "matiere",
                "annee",
                "has_sujet",
                "sujet_url",
                "presence",
                "cles_annales",
                "cles_copies",
            ).order_by("slug")
        )
        cles = cles_publiees() if any(ep.presence is None for ep in epreuves) else frozenset()
        fiches = []
        for epreuve in epreuves:
            presence = presence_de(epreuve, cles)
            fiches.append(
                {
                    "slug": epreuve.slug,
                    "concours": epreuve.concours,
                    "filiere": epreuve.filiere,
                    "matiere": epreuve.matiere,
                    "annee": epreuve.annee,
                    "sujet": document_disponible(epreuve, presence, "sujet"),
                    "sujet_url": url_officielle(epreuve, "sujet"),
                    "sujet_pdf": presence.sujet_pdf,
                    "apercu_sujet": presence.apercu_sujet,
                    "apercu_corrige": presence.apercu_corrige,
                }
            )
        self.stdout.write(json.dumps({"version": 1, "fiches": fiches}, ensure_ascii=False))
