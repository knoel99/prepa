"""Semis du contenu de démonstration versionné (fixtures/demo).

Rend le site démontrable sans corpus ni clé API : deux épreuves fictives « Démo »
avec un corrigé et une copie IA (seul contenu hébergé), plus un corrigé brut et un
corrigé guidé (`nature`, docs/CORRIGES.md) pour Maths A. Idempotent.

Les corrigés de démo portent une figure SVG versionnée
(`fixtures/demo/figures/<slug>/<nom>.svg`) : leurs liens relatifs passent par
`catalog.corriges.reecrire_figures`, comme à l'ingestion, et la vue figure sert ce
fichier pour les slugs `demo_…` quand le store n'en a pas. `make dev` montre donc
la fonctionnalité de bout en bout.

    python manage.py seed_demo
"""

from __future__ import annotations

from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.corriges import reecrire_figures
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures" / "demo"

# Épreuves de démo : métadonnées et copies Markdown. Les slugs sont posés à la main
# (sans accent) pour rester dans le convertisseur <slug:> des URLs.
EPREUVES = [
    {
        "slug": "demo_mp_maths-a_2024",
        "concours": "Démo",
        "filiere": "MP",
        "matiere": "Maths A",
        "annee": 2024,
        "copies": [
            ("demo", "copie_demo_mp_maths-a_2024_corrige.md", True),
            ("demo-brut", "copie_demo_mp_maths-a_2024_copie-ia.md", False),
        ],
        # Corrigés publiés : (nature, fichier). La revue sert d'`analyse` aux deux.
        "corriges": [
            (NatureCopie.CORRIGE_BRUT, "corrige-brut_demo_mp_maths-a_2024.md"),
            (NatureCopie.CORRIGE_GUIDE, "corrige-guide_demo_mp_maths-a_2024.md"),
        ],
        "revue": "revue_demo_mp_maths-a_2024.md",
    },
    {
        "slug": "demo_mp_physique_2023",
        "concours": "Démo",
        "filiere": "MP",
        "matiere": "Physique",
        "annee": 2023,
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
                    has_sujet=False,
                    has_rapport=False,
                ),
            )

            for provider, nom_copie, avec_rapport in spec["copies"]:
                contenu = (FIXTURES / nom_copie).read_text(encoding="utf-8")
                GeneratedCopy.objects.update_or_create(
                    epreuve=epreuve,
                    provider=provider,
                    nature=NatureCopie.COPIE,
                    defaults=dict(
                        model="demo",
                        contenu=contenu,
                        avec_rapport_jury=avec_rapport,
                        meta={"demo": True},
                    ),
                )

            corriges = spec.get("corriges", [])
            revue = spec.get("revue")
            analyse = (FIXTURES / revue).read_text(encoding="utf-8") if revue else ""
            for nature, nom in corriges:
                GeneratedCopy.objects.update_or_create(
                    epreuve=epreuve,
                    provider="demo",
                    nature=nature,
                    defaults=dict(
                        model="demo",
                        contenu=reecrire_figures(
                            (FIXTURES / nom).read_text(encoding="utf-8"), spec["slug"]
                        ).contenu,
                        analyse=analyse,
                        avec_rapport_jury=False,
                        meta={"demo": True},
                    ),
                )
            self.stdout.write(
                f"  ✓ {epreuve} ({len(spec['copies'])} copie(s), {len(corriges)} corrigé(s))"
            )

        self.stdout.write(self.style.SUCCESS("Contenu de démonstration semé (idempotent)."))
