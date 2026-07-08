"""Semis du contenu de démonstration versionné (fixtures/demo).

Rend le site démontrable et testable de bout en bout sans corpus ni clé API :
deux épreuves fictives « Démo » avec sujet (Markdown + PDF), rapport de jury, un
corrigé et une copie IA. Idempotent : réexécutable sans doublon.

    python manage.py seed_demo
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.models import Document, ExamContext, GeneratedCopy

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "demo"

# Épreuves de démo : (métadonnées, documents, copies). Les slugs sont posés à la main
# (sans accent) pour rester dans le convertisseur <slug:> des URLs.
EPREUVES = [
    {
        "slug": "demo_mp_maths-a_2024",
        "concours": "Démo",
        "filiere": "MP",
        "matiere": "Maths A",
        "annee": 2024,
        "documents": {
            Document.SUJET: ("sujet_demo_mp_maths-a_2024.md", "sujet_demo_mp_maths-a_2024.pdf"),
            Document.RAPPORT: (
                "rapport_demo_mp_maths-a_2024.md",
                "rapport_demo_mp_maths-a_2024.pdf",
            ),
        },
        "copies": [
            ("demo", "copie_demo_mp_maths-a_2024_corrige.md", True),
            ("demo-brut", "copie_demo_mp_maths-a_2024_copie-ia.md", False),
        ],
    },
    {
        "slug": "demo_mp_physique_2023",
        "concours": "Démo",
        "filiere": "MP",
        "matiere": "Physique",
        "annee": 2023,
        "documents": {
            Document.SUJET: ("sujet_demo_mp_physique_2023.md", "sujet_demo_mp_physique_2023.pdf"),
        },
        "copies": [],
    },
]


class Command(BaseCommand):
    help = "Sème les épreuves de démonstration (fixtures versionnées) dans le catalogue."

    @transaction.atomic
    def handle(self, *args, **options) -> None:
        if not FIXTURES.exists():
            raise CommandError(f"Fixtures de démo introuvables : {FIXTURES}")

        for spec in EPREUVES:
            epreuve, _ = ExamContext.objects.update_or_create(
                slug=spec["slug"],
                defaults=dict(
                    concours=spec["concours"],
                    filiere=spec["filiere"],
                    matiere=spec["matiere"],
                    annee=spec["annee"],
                    has_sujet=Document.SUJET in spec["documents"],
                    has_rapport=Document.RAPPORT in spec["documents"],
                ),
            )

            for type_doc, (nom_md, nom_pdf) in spec["documents"].items():
                markdown = (FIXTURES / nom_md).read_text(encoding="utf-8")
                pdf = (FIXTURES / nom_pdf).read_bytes() if (FIXTURES / nom_pdf).exists() else b""
                Document.objects.update_or_create(
                    epreuve=epreuve,
                    type=type_doc,
                    defaults=dict(
                        nom=nom_pdf,
                        fichier_pdf=pdf or None,
                        contenu_markdown=markdown,
                        taille=len(pdf),
                        sha256=hashlib.sha256(pdf).hexdigest() if pdf else "",
                    ),
                )

            for provider, nom_copie, avec_rapport in spec["copies"]:
                contenu = (FIXTURES / nom_copie).read_text(encoding="utf-8")
                GeneratedCopy.objects.update_or_create(
                    epreuve=epreuve,
                    provider=provider,
                    defaults=dict(
                        model="demo",
                        contenu=contenu,
                        avec_rapport_jury=avec_rapport,
                        meta={"demo": True},
                    ),
                )
            self.stdout.write(f"  ✓ {epreuve} ({len(spec['copies'])} copie(s))")

        self.stdout.write(self.style.SUCCESS("Contenu de démonstration semé (idempotent)."))
