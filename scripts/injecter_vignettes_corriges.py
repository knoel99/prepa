"""Injecte un lot de vignettes vérifié dans le store local ou le bucket de diffusion."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from publier_sujets import MOTIF_SHA, MOTIF_SLUG, deposer, empreinte, seau


def lire_image(chemin: Path, sha: str) -> bytes:
    with chemin.open("rb") as flux:
        contenu = flux.read(512 * 1024 + 1)
    if (
        len(contenu) > 512 * 1024
        or contenu[:4] != b"RIFF"
        or contenu[8:12] != b"WEBP"
        or empreinte(contenu) != sha
    ):
        raise ValueError(f"vignette invalide ou modifiée : {chemin.name}")
    return contenu


def main() -> int:
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("sortie", type=Path, help="répertoire de sortie de preparer_vignettes.py")
    destination = options.add_mutually_exclusive_group(required=True)
    destination.add_argument("--documents", type=Path, help="racine du store local Django")
    destination.add_argument("--publier", action="store_true", help="publie sur R2")
    args = options.parse_args()

    lot = json.loads((args.sortie / "lot-corriges.json").read_text(encoding="utf-8"))
    images = {}
    for notice in lot:
        slug, sha = notice["slug"], notice["sha256"]
        if not MOTIF_SLUG.fullmatch(slug) or ".." in slug or not MOTIF_SHA.fullmatch(sha):
            options.error("slug ou empreinte non valide")
        cle = f"apercus/corriges/{slug}.webp"
        if cle in images:
            options.error(f"vignette en double : {slug}")
        try:
            lire_image(args.sortie / cle, sha)
        except (OSError, ValueError) as erreur:
            options.error(str(erreur))
        images[cle] = sha

    if args.documents:
        if args.sortie.resolve() != args.documents.resolve():
            dossier = args.documents / "apercus" / "corriges"
            dossier.mkdir(parents=True, exist_ok=True)
            for cle, sha in images.items():
                (args.documents / cle).write_bytes(lire_image(args.sortie / cle, sha))
    elif images:
        diffusion = seau("R2_DIFFUSION")
        for cle, sha in images.items():
            deposer(
                diffusion, cle, lire_image(args.sortie / cle, sha), "image/webp", immutable=False
            )
    print(json.dumps({"vignettes_injectees": len(images)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
