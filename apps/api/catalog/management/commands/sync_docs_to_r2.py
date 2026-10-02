"""Envoie l'arbre local de documents vers Cloudflare R2.

Les clés d'objet sont les chemins relatifs (POSIX) sous la racine. Aucun secret
n'est écrit dans le dépôt : le client lit `R2_BUCKET`, `R2_ENDPOINT_URL`,
`R2_ACCESS_KEY_ID` et `R2_SECRET_ACCESS_KEY`.

    python manage.py sync_docs_to_r2 --dry-run
    python manage.py sync_docs_to_r2 --dir /chemin/documents --prefix annales
"""

from __future__ import annotations

from pathlib import Path

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.management.base import BaseCommand, CommandError

from catalog.document_store import (
    CleInvalide,
    client_s3,
    content_type_pour,
    normaliser_prefixe,
    parametres_r2,
    parcourir,
)


class Command(BaseCommand):
    help = "Envoie les PDF et Markdown locaux vers Cloudflare R2 (mêmes clés relatives)."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dir",
            type=Path,
            default=None,
            help="racine locale (défaut : BELLECOPIE_DOCUMENTS_DIR)",
        )
        parser.add_argument(
            "--prefix",
            default="",
            help="préfixe ajouté aux clés (ex. backup). Vide = chemins relatifs tels quels",
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="liste les clés sans ouvrir de session R2 ni exiger les secrets",
        )

    def handle(self, *args, **options) -> None:
        racine = options["dir"] or Path(settings.BELLECOPIE_DOCUMENTS_DIR)
        try:
            prefix = normaliser_prefixe(options["prefix"])
            acceptes, ignores = parcourir(racine, prefix)
        except CleInvalide as exc:
            raise CommandError(str(exc)) from exc
        except FileNotFoundError as exc:
            raise CommandError(f"dossier introuvable : {exc}") from exc

        if options["dry_run"]:
            self.stdout.write(f"dry-run : {len(acceptes)} fichier(s), {len(ignores)} ignoré(s).")
            for fichier in acceptes:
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

        for fichier in acceptes:
            client.upload_file(
                str(fichier.chemin),
                params["bucket"],
                fichier.cle,
                ExtraArgs={"ContentType": content_type_pour(fichier.cle)},
            )
        self.stdout.write(
            f"{len(acceptes)} fichier(s) envoyé(s) vers le bucket {params['bucket']}, "
            f"{len(ignores)} ignoré(s)."
        )
