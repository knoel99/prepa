"""OCR d'un PDF de programme via Mistral OCR → Markdown avec maths en LaTeX.

Mistral OCR est un service dédié au parsing de documents : il rend la mise en page,
les tableaux et la notation mathématique en Markdown + LaTeX, facturé à la page
(~2 $/1000 pages, moitié moins en batch). C'est ~20-40× moins cher que de faire
transcrire le PDF par Opus, pour un résultat au moins équivalent sur de la prose
mathématique. Traitement une seule fois : le .md produit est ensuite consommé tel
quel par le pipeline (bloc texte, hors plafond de pages de l'API Claude).

Mode fichier unique :
    python scripts/programme_ocr_mistral.py \\
        programmes/programme_mpsi_maths.pdf programmes/programme_mpsi_maths.md

Mode batch (convertit tous les PDF présents dans programmes/ sans .md jumeau) :
    python scripts/programme_ocr_mistral.py --batch
    python scripts/programme_ocr_mistral.py --batch --force   # re-convertit même si .md présent

Options communes :
    --model mistral-ocr-latest   (défaut : config.MISTRAL_OCR_MODEL)
    --dry-run                    affiche sans convertir

Dépendances : mistralai, pypdf (déjà dans le venv). Clé dans MISTRAL_API_KEY.
"""

from __future__ import annotations

import argparse
import base64
from pathlib import Path

from pypdf import PdfReader

from prepa import config  # charge .env (MISTRAL_API_KEY)

# L'export du symbole Mistral diffère selon la version du SDK.
try:  # SDK 1.x
    from mistralai import Mistral
except ImportError:  # SDK 2.x (top-level vide, classe sous client/)
    from mistralai.client import Mistral

# Limites d'une requête OCR standard.
MAX_PAGES = 1000
MAX_BYTES = 50 * 1024 * 1024
PRIX_PAR_PAGE = 0.002  # USD, tarif standard (0.001 en batch)


def ocr_pdf(client: Mistral, model: str, pdf: Path) -> str:
    data = pdf.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{pdf.name} dépasse 50 Mo ({len(data)} octets).")
    n_pages = len(PdfReader(str(pdf)).pages)
    if n_pages > MAX_PAGES:
        raise SystemExit(f"{pdf.name} fait {n_pages} pages (> {MAX_PAGES} par requête).")

    b64 = base64.standard_b64encode(data).decode()
    resp = client.ocr.process(
        model=model,
        document={"type": "document_url", "document_url": f"data:application/pdf;base64,{b64}"},
        table_format="markdown",
        include_image_base64=False,
    )
    pages = sorted(resp.pages, key=lambda p: p.index)
    print(f"  {len(pages)} page(s) OCR — coût ≈ {len(pages) * PRIX_PAR_PAGE:.3f} $")
    return "\n\n".join(p.markdown for p in pages).strip() + "\n"


PROGRAMMES_DIR = Path(__file__).resolve().parents[1] / "programmes"


def main() -> int:
    ap = argparse.ArgumentParser(description="OCR d'un PDF de programme via Mistral OCR.")
    ap.add_argument("source", nargs="?", type=Path, help="PDF du programme (mode fichier unique)")
    ap.add_argument("sortie", nargs="?", type=Path, help="fichier .md de sortie (mode fichier unique)")
    ap.add_argument("--model", default=config.MISTRAL_OCR_MODEL, help="modèle OCR Mistral")
    ap.add_argument("--batch", action="store_true",
                    help="convertit tous les PDF de programmes/ sans .md jumeau")
    ap.add_argument("--force", action="store_true",
                    help="(batch) re-convertit même si le .md existe déjà")
    ap.add_argument("--dry-run", action="store_true",
                    help="affiche ce qui serait converti sans appeler l'API")
    args = ap.parse_args()

    if not args.batch and (args.source is None or args.sortie is None):
        ap.error("Fournir source et sortie, ou utiliser --batch.")

    config.require_env("MISTRAL_API_KEY")

    if args.batch:
        pdfs = sorted(PROGRAMMES_DIR.glob("*.pdf"))
        if not pdfs:
            print(f"Aucun PDF trouvé dans {PROGRAMMES_DIR}")
            return 0
        todo = [(p, p.with_suffix(".md")) for p in pdfs
                if args.force or not p.with_suffix(".md").exists()]
        skipped = len(pdfs) - len(todo)
        if skipped:
            print(f"  [skip] {skipped} PDF déjà convertis (--force pour reconvertir)")
        if not todo:
            print("Rien à faire.")
            return 0
        if args.dry_run:
            for src, dst in todo:
                print(f"  [dry]  {src.name} → {dst.name}")
            return 0
        client = Mistral(api_key=config.require_env("MISTRAL_API_KEY"))
        errors = 0
        for src, dst in todo:
            try:
                print(f"{src.name} → {dst.name} ({args.model})")
                md = ocr_pdf(client, args.model, src)
                dst.write_text(md, encoding="utf-8")
                print(f"  écrit ({len(md)} caractères)")
            except Exception as exc:
                print(f"  ERREUR : {exc}")
                errors += 1
        return 0 if errors == 0 else 1

    # Mode fichier unique
    if args.dry_run:
        print(f"  [dry]  {args.source.name} → {args.sortie.name}")
        return 0
    client = Mistral(api_key=config.require_env("MISTRAL_API_KEY"))
    print(f"{args.source.name} → {args.sortie.name} ({args.model})")
    markdown = ocr_pdf(client, args.model, args.source)
    args.sortie.write_text(markdown, encoding="utf-8")
    print(f"écrit : {args.sortie} ({len(markdown)} caractères)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
