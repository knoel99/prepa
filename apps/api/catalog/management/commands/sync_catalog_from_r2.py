"""Aligne les fiches du catalogue sur les objets du seau R2.

Lit ``annales/`` et ``copies/``. N'écrit que si les deux listes sont complètes
et réussies. Une liste en erreur, tronquée, ou vide alors que des fiches
gardent un document de ce préfixe : zéro écriture, aucun retrait.

``--dry-run`` affiche le diff et n'écrit rien. Sans écart, aucune écriture,
y compris ``updated_at``. Le passage qui écrit tient dans une transaction.

Ensuite, le Markdown des corrigés publiés (``corriges/<slug>/{brut,guide}.md``)
est relu quand son ETag a changé, et ``contenu`` mis à jour en base
(``catalog.sync_corriges``). Indépendant du premier passage : l'un peut
échouer sans bloquer l'autre.

    python manage.py sync_catalog_from_r2
    python manage.py sync_catalog_from_r2 --dry-run
"""

from __future__ import annotations

from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.cache_markdown import vider_cache_markdown
from catalog.document_store import client_s3, parametres_r2, variables_r2_manquantes
from catalog.models import ExamContext
from catalog.sync_corriges import decrire as decrire_corriges
from catalog.sync_corriges import rafraichir_corriges
from catalog.sync_r2 import (
    ListeInutilisable,
    appliquer_deplacements,
    decrire,
    deplacements,
    ecrire,
    jeu_canonique,
    liens_effectifs,
    lire_prefixe,
    preparer,
)


def charger_listes() -> tuple[set[str], set[str]]:
    """Listes brutes ``annales/`` et ``copies/``. Lève si l'une est inutilisable."""
    try:
        params = parametres_r2()
        client = client_s3(
            endpoint_url=params["endpoint_url"],
            access_key_id=params["access_key_id"],
            secret_access_key=params["secret_access_key"],
        )
    except ImproperlyConfigured as exc:
        raise ListeInutilisable(str(exc)) from exc
    annales = lire_prefixe(client, params["bucket"], "annales")
    copies = lire_prefixe(client, params["bucket"], "copies")
    return annales, copies


class Command(BaseCommand):
    help = (
        "Aligne les fiches sur les clés hiérarchiques de R2. "
        "N'écrit rien si la liste est incomplète, ni s'il n'y a pas d'écart."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="affiche le diff sans écrire",
        )

    def handle(self, *args, **options) -> None:
        self._fiches(options)
        self._corriges(options)

    def _corriges(self, options) -> None:
        # Sans R2 (dev, tests), rien à relire : les corrigés viennent d'ingest_catalog.
        if variables_r2_manquantes():
            return
        try:
            params = parametres_r2()
            client = client_s3(
                endpoint_url=params["endpoint_url"],
                access_key_id=params["access_key_id"],
                secret_access_key=params["secret_access_key"],
            )
            bilan = rafraichir_corriges(client, params["bucket"], dry_run=options["dry_run"])
        except (ImproperlyConfigured, ListeInutilisable) as exc:
            self.stderr.write(f"Corrigés : liste inutilisable ({exc}). Aucune écriture.")
            return
        for ligne in decrire_corriges(bilan):
            self.stdout.write(ligne)
        if bilan.mis_a_jour and not options["dry_run"]:
            vider_cache_markdown()

    def _fiches(self, options) -> None:
        try:
            annales, copies = charger_listes()
            brut = set(annales) | set(copies)
            moves = deplacements(brut)
            virtuel = jeu_canonique(brut, moves)
            epreuves = list(ExamContext.objects.all())
            plan = preparer(
                {cle for cle in virtuel if cle.startswith("annales/")},
                {cle for cle in virtuel if cle.startswith("copies/")},
                epreuves,
                liens_effectifs(brut, epreuves),
            )
        except ListeInutilisable as exc:
            self.stderr.write(f"Liste inutilisable ({exc}). Aucune écriture.")
            return

        for move in moves:
            self.stdout.write(f"déplacer {move.source} vers {move.destination}")
        for ligne in decrire(plan):
            self.stdout.write(ligne)
        if options["dry_run"]:
            self.stdout.write("Dry-run terminé. Rien n'a été écrit.")
            return
        if not plan.a_un_diff and not moves:
            return
        if plan.a_un_diff:
            with transaction.atomic():
                ecrire(plan)
            # Après le commit : un corps mis en cache sur l'ancienne clé
            # ne doit pas survivre au déplacement des chemins.
            vider_cache_markdown()
        if moves:
            deplacer_objets(moves)
            vider_cache_markdown()


def deplacer_objets(moves) -> None:
    """Déplace les objets du seau. Une liste incomplète n'arrive pas jusqu'ici."""
    params = parametres_r2()
    client = client_s3(
        endpoint_url=params["endpoint_url"],
        access_key_id=params["access_key_id"],
        secret_access_key=params["secret_access_key"],
    )
    appliquer_deplacements(client, params["bucket"], moves)
