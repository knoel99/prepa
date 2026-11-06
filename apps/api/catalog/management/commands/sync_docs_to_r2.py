"""Envoie des documents locaux vers Cloudflare R2.

Deux modes :

- **miroir** (défaut) : recopie un arbre déjà rangé selon les clés du store
  (``annales/<slug>/sujet.pdf``, ``copies/<slug>.md``, …) ;
- **canonique** (``--canonique``) : lit le corpus du moteur
  (``data/sources/annales``, ``data/generated/copies``, ``data/generated/corriges``,
  ``data/sources/programmes``) et le projette vers ces mêmes clés (les corrigés vers
  ``corriges/<slug>/brut.md`` et ``corriges/<slug>/guide.md``, leurs exports
  ``corrige-<nature>_<slug>.{pdf,tex}`` vers ``corriges/<slug>/<nature>.{pdf,tex}``
  quand ils existent — aussi sous le slug de chaque fiche par filière pour une
  épreuve commune —, leurs figures ``figures/<slug>/<nom>.svg`` vers
  ``corriges/<slug>/figures/<nom>.svg``, sans ``src/``). Les fichiers locaux ne
  sont pas renommés. Réexécuter réécrit les mêmes clés.

La commande cible toujours R2, quel que soit ``DOCUMENT_STORAGE`` (sélecteur
de lecture). ``--dry-run`` n'ouvre pas de session et n'exige pas de secret.

    python manage.py sync_docs_to_r2 --canonique --dry-run
    python manage.py sync_docs_to_r2 --canonique
    python manage.py sync_docs_to_r2 --dir /chemin/documents --prefix annales
"""

from __future__ import annotations

from pathlib import Path

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand, CommandError

from catalog.document_store import (
    CleInvalide,
    FichierLocal,
    client_s3,
    content_type_pour,
    normaliser_cle,
    normaliser_prefixe,
    parametres_r2,
    parcourir,
)
from catalog.publication import plan_canonique


class Command(BaseCommand):
    help = "Envoie les PDF, Markdown et figures SVG locaux vers Cloudflare R2."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--canonique",
            action="store_true",
            help=(
                "projette le corpus moteur vers annales/<slug>/, copies/<slug>, "
                "corriges/<slug>/ et programmes/ (au lieu de recopier --dir tel quel)"
            ),
        )
        parser.add_argument(
            "--dir",
            type=Path,
            default=None,
            help="racine du mode miroir (défaut : BELLECOPIE_DOCUMENTS_DIR)",
        )
        parser.add_argument(
            "--annales-dir",
            type=Path,
            default=None,
            help="mode canonique : annales locales (défaut : data/sources/annales)",
        )
        parser.add_argument(
            "--copies-dir",
            type=Path,
            default=None,
            help="mode canonique : copies générées (défaut : data/generated/copies)",
        )
        parser.add_argument(
            "--corriges-dir",
            type=Path,
            default=None,
            help=(
                "mode canonique : corrigés brut/guidé et leurs figures SVG "
                "(défaut : data/generated/corriges)"
            ),
        )
        parser.add_argument(
            "--programmes-dir",
            type=Path,
            default=None,
            help="mode canonique : programmes (défaut : data/sources/programmes)",
        )
        parser.add_argument(
            "--sujets-latex-dir",
            type=Path,
            default=None,
            help=(
                "mode canonique : sujets transcrits en LaTeX (<slug>/sujet.{tex,pdf}) "
                "→ annales/<slug>/sujet.tex et sujet-latex.pdf (défaut : aucun)"
            ),
        )
        parser.add_argument(
            "--prefix",
            default="",
            help="préfixe ajouté aux clés (ex. backup). Vide = clés telles quelles",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="liste les clés sans ouvrir de session R2 ni exiger les secrets",
        )

    def handle(self, *args, **options) -> None:
        if options["canonique"] and options["dir"] is not None:
            raise CommandError("--canonique et --dir s'excluent : choisir un seul mode")
        try:
            prefix = normaliser_prefixe(options["prefix"])
            if options["canonique"]:
                fichiers, ignores = self._plan_canonique(options)
            else:
                racine = options["dir"] or Path(settings.BELLECOPIE_DOCUMENTS_DIR)
                fichiers, bruts = parcourir(racine, prefix)
                ignores = [str(chemin) for chemin in bruts]
                prefix = ""  # déjà appliqué par parcourir
        except CleInvalide as exc:
            raise CommandError(str(exc)) from exc
        except FileNotFoundError as exc:
            raise CommandError(f"dossier introuvable : {exc}") from exc

        if prefix:
            fichiers = [_avec_prefixe(prefix, fichier) for fichier in fichiers]

        if options["dry_run"]:
            self.stdout.write(f"dry-run : {len(fichiers)} fichier(s), {len(ignores)} ignoré(s).")
            for fichier in fichiers:
                if options["canonique"]:
                    self.stdout.write(f"{fichier.cle}\t{fichier.chemin}")
                else:
                    self.stdout.write(fichier.cle)
            return

        try:
            params = parametres_r2()
            client = client_s3(
                endpoint_url=params["endpoint_url"],
                access_key_id=params["access_key_id"],
                secret_access_key=params["secret_access_key"],
            )
        except ImproperlyConfigured as exc:
            raise CommandError(str(exc)) from exc

        for fichier in fichiers:
            client.upload_file(
                str(fichier.chemin),
                params["bucket"],
                fichier.cle,
                ExtraArgs={"ContentType": content_type_pour(fichier.cle)},
            )
        self.stdout.write(
            f"{len(fichiers)} fichier(s) envoyé(s) vers le bucket {params['bucket']}, "
            f"{len(ignores)} ignoré(s)."
        )

    def _plan_canonique(self, options) -> tuple[list[FichierLocal], list[str]]:
        from bellecopie import config

        annales = self._dossier(options["annales_dir"], config.ANNALES_DIR, "annales")
        copies = self._dossier(options["copies_dir"], config.COPIES_DIR, "copies")
        corriges = self._dossier(options["corriges_dir"], config.CORRIGES_DIR, "corriges")
        programmes = self._dossier(options["programmes_dir"], config.PROGRAMMES_DIR, "programmes")
        sujets_latex = None
        if options.get("sujets_latex_dir") is not None:
            sujets_latex = self._dossier(options["sujets_latex_dir"], Path(), "sujets LaTeX")
        return plan_canonique(
            annales_dir=annales,
            copies_dir=copies,
            corriges_dir=corriges,
            programmes_dir=programmes,
            sujets_latex_dir=sujets_latex,
        )

    def _dossier(self, explicite: Path | None, defaut: Path, etiquette: str) -> Path | None:
        if explicite is not None:
            if not explicite.is_dir():
                raise CommandError(f"dossier introuvable : {explicite}")
            return explicite
        if not defaut.is_dir():
            self.stdout.write(self.style.WARNING(f"{etiquette} absent, ignoré : {defaut}"))
            return None
        return defaut


def _avec_prefixe(prefix: str, fichier: FichierLocal) -> FichierLocal:
    return FichierLocal(normaliser_cle(f"{prefix}/{fichier.cle}"), fichier.chemin)
