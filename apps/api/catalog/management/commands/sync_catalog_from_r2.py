"""Aligne les fiches du catalogue sur les objets du seau R2.

Lit ``annales/`` et ``copies/``. N'écrit que si les deux listes sont complètes
et réussies. Une liste en erreur, tronquée, ou vide alors que des fiches
gardent un document de ce préfixe : zéro écriture, aucun retrait.

``--dry-run`` affiche le diff et n'écrit rien. Sans écart, aucune écriture,
y compris ``updated_at``. Le passage qui écrit tient dans une transaction.

    python manage.py sync_catalog_from_r2
    python manage.py sync_catalog_from_r2 --dry-run
"""

from __future__ import annotations

from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.document_store import client_s3, parametres_r2
from catalog.models import ExamContext
from catalog.sync_r2 import ListeInutilisable, decrire, ecrire, lire_prefixe, preparer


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
        try:
            annales, copies = charger_listes()
            plan = preparer(annales, copies, ExamContext.objects.all())
        except ListeInutilisable as exc:
            self.stderr.write(f"Liste inutilisable ({exc}). Aucune écriture.")
            return

        for ligne in decrire(plan):
            self.stdout.write(ligne)
        if options["dry_run"]:
            self.stdout.write("Dry-run terminé. Rien n'a été écrit.")
            return
        if not plan.a_un_diff:
            return
        with transaction.atomic():
            ecrire(plan)
