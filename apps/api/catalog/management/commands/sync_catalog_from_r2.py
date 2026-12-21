"""Aligne les fiches du catalogue sur les objets du seau R2.

Une seule lecture de ``annales/``, ``copies/`` et ``corriges/`` (ETag compris). Une
liste en erreur, tronquée, ou vide alors que des fiches gardent un document de ce
préfixe : zéro écriture, aucun retrait. Sans R2 configuré, la commande ne fait rien.

Puis, sur le même inventaire : le Markdown des corrigés publiés est relu quand son
ETag a changé, et une clé de corrigé sans ligne en base crée ses lignes
(``catalog.sync_corriges``) ; la colonne ``presence`` est alignée ; les corrigés en
base absents de R2 sont signalés. ``--dry-run`` affiche le diff et n'écrit rien.
Lancée par ``make pipeline-r2`` et par le ``preDeployCommand`` de l'API
(``docs/PIPELINE.md``).

    python manage.py sync_catalog_from_r2
    python manage.py sync_catalog_from_r2 --dry-run
"""

from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.cache_markdown import vider_cache_markdown
from catalog.document_store import client_r2, variables_r2_manquantes
from catalog.models import ExamContext
from catalog.presence import PREFIXES_PUBLIES, aligner_presence
from catalog.sync_corriges import (
    absents,
    creer_corriges_absents,
    decrire_creation,
    etags_corriges,
    etags_metas,
    rafraichir_contributions,
    rafraichir_corriges,
)
from catalog.sync_corriges import decrire as decrire_corriges
from catalog.sync_r2 import (
    ListeInutilisable,
    appliquer_deplacements,
    decrire,
    deplacements,
    ecrire,
    jeu_canonique,
    liens_effectifs,
    lire_objets,
    preparer,
)


def charger_metadonnees(client, bucket: str) -> dict[str, tuple[str, str]]:
    """Inventaire des documents et aperçus publiés, avec ETag et LastModified."""
    objets: dict[str, tuple[str, str]] = {}
    for prefixe in PREFIXES_PUBLIES:
        objets.update(lire_objets(client, bucket, prefixe))
    return objets


def _epreuves_du_plan():
    """Itère les fiches dont le plan a besoin. Pas de ``list(objects.all())``."""
    return tuple(
        ExamContext.objects.only(
            "id",
            "slug",
            "concours",
            "filiere",
            "matiere",
            "annee",
            "has_sujet",
            "has_rapport",
            "sujet_url",
            "rapport_url",
            "chemin_sujet_md",
            "chemin_rapport_md",
            "chemin_copie_md",
            "cles_copies",
            "filieres_liees",
            "cles_annales",
        ).iterator(chunk_size=200)
    )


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
        if variables_r2_manquantes():
            self.stderr.write("R2 non configuré. Aucune écriture.")
            return
        client, bucket = client_r2()
        try:
            meta = charger_metadonnees(client, bucket)
        except ListeInutilisable as exc:
            self.stderr.write(f"Liste inutilisable ({exc}). Aucune écriture.")
            return
        dry_run = options["dry_run"]
        fiches_ok = self._fiches(client, bucket, meta, dry_run)
        self._corriges(client, bucket, etags_corriges(meta), dry_run)
        # Après la création : une ligne toute neuve reçoit aussi son journal (✓✓ du catalogue).
        journal = rafraichir_contributions(client, bucket, etags_metas(meta), dry_run=dry_run)
        for slug, nature, cle in journal.mis_a_jour:
            self.stdout.write(f"journal des interventions mis à jour : {slug} [{nature}] {cle}")
        for erreur in journal.erreurs:
            self.stdout.write(f"journal illisible : {erreur}")
        # Après les corrigés : une fiche créée pour un corrigé reçoit sa présence R2.
        if fiches_ok and not dry_run:
            aligner_presence(frozenset(meta))
        for ligne in absents(set(meta)):
            self.stdout.write(ligne)

    def _corriges(self, client, bucket: str, etags: dict[str, str], dry_run: bool) -> None:
        bilan = rafraichir_corriges(client, bucket, etags, dry_run=dry_run)
        for ligne in decrire_corriges(bilan):
            self.stdout.write(ligne)
        creation = creer_corriges_absents(client, bucket, etags, dry_run=dry_run)
        for ligne in decrire_creation(creation, dry_run=dry_run):
            self.stdout.write(ligne)
        if (bilan.mis_a_jour or creation.lignes_creees) and not dry_run:
            vider_cache_markdown()

    def _fiches(self, client, bucket: str, meta: dict[str, tuple[str, str]], dry_run) -> bool:
        try:
            brut = {cle for cle in meta if cle.startswith(("annales/", "copies/"))}
            moves = deplacements(brut)
            virtuel = jeu_canonique(brut, moves)
            epreuves = _epreuves_du_plan()
            plan = preparer(
                {cle for cle in virtuel if cle.startswith("annales/")},
                {cle for cle in virtuel if cle.startswith("copies/")},
                epreuves,
                liens_effectifs(brut, epreuves),
            )
        except ListeInutilisable as exc:
            self.stderr.write(f"Liste inutilisable ({exc}). Aucune écriture.")
            return False

        for move in moves:
            self.stdout.write(f"déplacer {move.source} vers {move.destination}")
        for ligne in decrire(plan):
            self.stdout.write(ligne)
        if dry_run:
            self.stdout.write("Dry-run terminé. Rien n'a été écrit.")
            return False
        # Copies d'abord : si R2 échoue, la base garde les anciennes clés, encore présentes.
        if moves:
            appliquer_deplacements(client, bucket, moves, supprimer_sources=False)
        if plan.a_un_diff:
            with transaction.atomic():
                ecrire(plan)
            # Après le commit : un corps mis en cache sur l'ancienne clé
            # ne doit pas survivre au déplacement des chemins.
            vider_cache_markdown()
        if moves:
            appliquer_deplacements(client, bucket, moves)
            vider_cache_markdown()
        return True
