"""OCR d'un PDF de programme via Mistral OCR → Markdown avec maths en LaTeX.

Mistral OCR est un service dédié au parsing de documents : il rend la mise en page,
les tableaux et la notation mathématique en Markdown + LaTeX, facturé à la page
(~2 $/1000 pages, moitié moins en batch). C'est ~20-40× moins cher que de faire
transcrire le PDF par Opus, pour un résultat au moins équivalent sur de la prose
mathématique. Traitement une seule fois : le .md produit est ensuite consommé tel
quel par le pipeline (bloc texte, hors plafond de pages de l'API Claude).

Usage :
    python scripts/programme_ocr_mistral.py \\
        programmes/programme_mpsi_maths.pdf programmes/programme_mpsi_maths.md
    # option : --model mistral-ocr-latest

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


def main() -> int:
    ap = argparse.ArgumentParser(description="OCR d'un PDF de programme via Mistral OCR.")
    ap.add_argument("source", type=Path, help="PDF du programme")
    ap.add_argument("sortie", type=Path, help="fichier .md de sortie")
    ap.add_argument("--model", default=config.MISTRAL_OCR_MODEL, help="modèle OCR Mistral")
    args = ap.parse_args()

    config.require_env("MISTRAL_API_KEY")
    client = Mistral(api_key=config.require_env("MISTRAL_API_KEY"))

    print(f"{args.source.name} → {args.sortie.name} ({args.model})")
    markdown = ocr_pdf(client, args.model, args.source)
    args.sortie.write_text(markdown, encoding="utf-8")
    print(f"écrit : {args.sortie} ({len(markdown)} caractères)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
