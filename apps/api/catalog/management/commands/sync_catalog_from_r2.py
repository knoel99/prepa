"""Aligne les fiches du catalogue sur les objets du seau R2.

Lit ``annales/``, ``copies/`` et ``corriges/`` avec ETag et LastModified.
L'empreinte de cet inventaire est retenue. Un passage identique n'écrit rien
et ne charge pas les épreuves. Une liste en erreur, tronquée, ou vide alors
que des fiches gardent un document de ce préfixe : zéro écriture, aucun retrait.

``--dry-run`` affiche le diff et n'écrit rien. Sans écart, aucune écriture,
y compris ``updated_at``. Le passage qui écrit tient dans une transaction.

Ensuite, le Markdown des corrigés publiés (``corriges/<slug>/{brut,guide}.md``)
est relu quand son ETag a changé, et ``contenu`` mis à jour en base
(``catalog.sync_corriges``). Une clé de corrigé **sans ligne en base** crée ses
lignes ``corrige_brut`` / ``corrige_guide`` (fiches par filière d'une épreuve commune,
fiche créée si elle manque, valeurs par défaut pour ce que R2 ne porte pas : voir
``catalog.sync_corriges``), y compris quand l'empreinte de l'inventaire n'a pas changé.
La commande signale les corrigés en base absents de R2. Lancée par `make pipeline-r2`
et par le `preDeployCommand` de l'API, pas par un fil du process web.

    python manage.py sync_catalog_from_r2
    python manage.py sync_catalog_from_r2 --dry-run
"""

from __future__ import annotations

from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.cache_markdown import vider_cache_markdown
from catalog.document_store import client_s3, parametres_r2, variables_r2_manquantes
from catalog.models import EmpreinteR2, ExamContext
from catalog.presence import aligner_presence
from catalog.sync_corriges import (
    PREFIXE as PREFIXE_CORRIGES,
)
from catalog.sync_corriges import (
    absents,
    creer_corriges_absents,
    decrire_creation,
    rafraichir_corriges,
)
from catalog.sync_corriges import decrire as decrire_corriges
from catalog.sync_r2 import (
    ListeInutilisable,
    appliquer_deplacements,
    decrire,
    deplacements,
    ecrire,
    empreinte_objets,
    jeu_canonique,
    liens_effectifs,
    lire_objets,
    lire_prefixe,
    preparer,
)


def _client_r2():
    try:
        params = parametres_r2()
        client = client_s3(
            endpoint_url=params["endpoint_url"],
            access_key_id=params["access_key_id"],
            secret_access_key=params["secret_access_key"],
        )
    except ImproperlyConfigured as exc:
        raise ListeInutilisable(str(exc)) from exc
    return client, params["bucket"]


def charger_listes() -> tuple[set[str], set[str]]:
    """Listes brutes ``annales/`` et ``copies/``. Lève si l'une est inutilisable."""
    client, bucket = _client_r2()
    annales = lire_prefixe(client, bucket, "annales")
    copies = lire_prefixe(client, bucket, "copies")
    return annales, copies


def charger_metadonnees() -> dict[str, tuple[str, str]]:
    """Inventaire ``annales/``, ``copies/`` et ``corriges/`` avec ETag et LastModified."""
    client, bucket = _client_r2()
    objets: dict[str, tuple[str, str]] = {}
    for prefixe in ("annales", "copies", "corriges"):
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
        meta = None
        if not variables_r2_manquantes():
            try:
                meta = charger_metadonnees()
            except ListeInutilisable as exc:
                self.stderr.write(f"Liste inutilisable ({exc}). Aucune écriture.")
                self._corriges(options)
                return
            if self._sans_changement(meta, options):
                # Même inventaire : rien à relire, mais un corrigé publié sur R2 avant
                # ce code (ou une ligne effacée) n'a peut-être pas encore de ligne.
                self._creer_corriges(options, meta)
                self._aligner_vides(meta, options)
                self._signaler_absents(meta)
                return
        fiches_ok = self._fiches(options, meta)
        corriges_ok = self._corriges(options)
        # Après les corrigés : une fiche créée pour un corrigé reçoit sa présence R2.
        if fiches_ok and meta is not None and not options["dry_run"]:
            aligner_presence(frozenset(meta))
        if fiches_ok and corriges_ok and meta is not None and not options["dry_run"]:
            self._memoriser(meta)
        if meta is not None:
            self._signaler_absents(meta)

    def _sans_changement(self, meta: dict[str, tuple[str, str]], options) -> bool:
        if options["dry_run"]:
            return False
        stockee = EmpreinteR2.objects.values_list("empreinte", flat=True).first()
        return bool(stockee) and stockee == empreinte_objets(meta)

    def _aligner_vides(self, meta: dict[str, tuple[str, str]], options) -> None:
        if options["dry_run"]:
            return
        aligner_presence(frozenset(meta), seulement_vides=True)

    def _memoriser(self, meta: dict[str, tuple[str, str]]) -> None:
        valeur = empreinte_objets(meta)
        ligne = EmpreinteR2.objects.first()
        if ligne is None:
            EmpreinteR2.objects.create(empreinte=valeur)
            return
        if ligne.empreinte == valeur:
            return
        ligne.empreinte = valeur
        ligne.save(update_fields=["empreinte", "relevee_le"])

    def _signaler_absents(self, meta: dict[str, tuple[str, str]]) -> None:
        for ligne in absents(set(meta)):
            self.stdout.write(ligne)

    def _corriges(self, options) -> bool:
        # Sans R2 (dev, tests), rien à relire : les corrigés viennent d'ingest_catalog.
        if variables_r2_manquantes():
            return True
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
            return False
        for ligne in decrire_corriges(bilan):
            self.stdout.write(ligne)
        if bilan.mis_a_jour and not options["dry_run"]:
            vider_cache_markdown()
        return self._creer_corriges(options, None, client=client, bucket=params["bucket"])

    def _creer_corriges(self, options, meta, *, client=None, bucket=None) -> bool:
        """Lignes des corrigés publiés sur R2 sans ligne en base (``sync_corriges``)."""
        etags = None
        if meta is not None:
            etags = {
                cle: etag
                for cle, (etag, _modifie) in meta.items()
                if cle.startswith(PREFIXE_CORRIGES) and cle.endswith(("/brut.md", "/guide.md"))
            }
            if not etags:
                return True
        try:
            if client is None:
                client, bucket = _client_r2()
            bilan = creer_corriges_absents(client, bucket, dry_run=options["dry_run"], etags=etags)
        except ListeInutilisable as exc:
            self.stderr.write(f"Corrigés : liste inutilisable ({exc}). Aucune création.")
            return False
        for ligne in decrire_creation(bilan, dry_run=options["dry_run"]):
            self.stdout.write(ligne)
        if bilan.lignes_creees and not options["dry_run"]:
            vider_cache_markdown()
        return True

    def _fiches(self, options, meta: dict[str, tuple[str, str]] | None) -> bool:
        try:
            if meta is None:
                annales, copies = charger_listes()
            else:
                annales = {cle for cle in meta if cle.startswith("annales/")}
                copies = {cle for cle in meta if cle.startswith("copies/")}
            brut = set(annales) | set(copies)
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
        if options["dry_run"]:
            self.stdout.write("Dry-run terminé. Rien n'a été écrit.")
            return False
        if not plan.a_un_diff and not moves:
            return True
        if plan.a_un_diff:
            with transaction.atomic():
                ecrire(plan)
            # Après le commit : un corps mis en cache sur l'ancienne clé
            # ne doit pas survivre au déplacement des chemins.
            vider_cache_markdown()
        if moves:
            deplacer_objets(moves)
            vider_cache_markdown()
        return True


def deplacer_objets(moves) -> None:
    """Déplace les objets du seau. Une liste incomplète n'arrive pas jusqu'ici."""
    params = parametres_r2()
    client = client_s3(
        endpoint_url=params["endpoint_url"],
        access_key_id=params["access_key_id"],
        secret_access_key=params["secret_access_key"],
    )
    appliquer_deplacements(client, params["bucket"], moves)
