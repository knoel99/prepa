"""OCR d'un PDF via Mistral OCR → Markdown avec maths en LaTeX.

Mistral OCR rend la mise en page, les tableaux et la notation mathématique en
Markdown + LaTeX, facturé à la page (~2 $/1000 pages). ~20-40× moins cher que de
faire transcrire le PDF par Opus, pour un résultat au moins équivalent sur de la
prose mathématique. Le .md produit est ensuite injecté tel quel (bloc texte, hors
plafond de pages de l'API Claude).

Dépendances : mistralai, pypdf (extra `ocr`). Clé dans MISTRAL_API_KEY.
"""

from __future__ import annotations

import argparse
import base64
from pathlib import Path

from .. import config

# Limites d'une requête OCR standard.
MAX_PAGES = 1000
MAX_BYTES = 50 * 1024 * 1024
PRIX_PAR_PAGE = 0.002  # USD, tarif standard (0.001 en batch)


def _client():
    """Crée un client Mistral (import tardif : l'extra `ocr` est optionnel)."""
    try:  # SDK 1.x
        from mistralai import Mistral
    except ImportError:  # SDK 2.x (top-level vide, classe sous client/)
        from mistralai.client import Mistral
    return Mistral(api_key=config.require_env("MISTRAL_API_KEY"))


def ocr_pdf(pdf: Path, model: str | None = None, client=None) -> str:
    """OCR d'un PDF -> Markdown (texte). Crée un client Mistral si non fourni."""
    from pypdf import PdfReader

    model = model or config.MISTRAL_OCR_MODEL
    client = client or _client()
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
    return "\n\n".join(page_markdown(p) for p in pages).strip() + "\n"


def page_markdown(page) -> str:
    """Markdown d'une page, tableaux réinsérés à leur place.

    Avec ``table_format="markdown"``, Mistral sort chaque tableau de ``page.markdown`` et
    n'y laisse qu'un lien ``[tbl-0.md](tbl-0.md)`` ; le contenu est dans ``page.tables``.
    Les programmes CPGE sont rédigés en tableaux (contenus, capacités) : sans cette
    réinsertion, l'essentiel du texte manquait au ``.md``.
    """
    texte = page.markdown
    for table in getattr(page, "tables", None) or []:
        lien = f"[{table.id}]({table.id})"
        contenu = "\n" + table.content.strip() + "\n"
        if lien in texte:
            texte = texte.replace(lien, contenu)
        else:
            texte += "\n\n" + contenu
    return texte


def to_markdown(pdf: Path, force: bool = False, model: str | None = None) -> Path:
    """Convertit `pdf` en `.md` jumeau (mémoïsé) et renvoie le chemin du `.md`.

    Appelable à la volée : si le `.md` existe et est au moins aussi récent que le PDF,
    il est réutilisé sans appel API. `force=True` reconvertit systématiquement.
    """
    pdf = Path(pdf)
    md = pdf.with_suffix(".md")
    if md.exists() and not force and md.stat().st_mtime >= pdf.stat().st_mtime:
        return md
    print(f"[ocr] {pdf.name} → {md.name}")
    md.write_text(ocr_pdf(pdf, model=model), encoding="utf-8")
    return md


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="bellecopie convert",
        description="OCR de PDF (programmes…) en Markdown via Mistral OCR.",
    )
    ap.add_argument("source", nargs="?", type=Path, help="PDF à convertir (mode fichier unique)")
    ap.add_argument("sortie", nargs="?", type=Path, help="fichier .md de sortie (optionnel)")
    ap.add_argument("--model", default=config.MISTRAL_OCR_MODEL, help="modèle OCR Mistral")
    ap.add_argument(
        "--batch",
        action="store_true",
        help="convertit tous les PDF de data/sources/programmes/ sans .md jumeau",
    )
    ap.add_argument("--force", action="store_true", help="reconvertit même si le .md existe déjà")
    ap.add_argument(
        "--dry-run", action="store_true", help="affiche ce qui serait converti sans appeler l'API"
    )
    args = ap.parse_args(argv)

    if not args.batch and args.source is None:
        ap.error("Fournir un PDF source, ou utiliser --batch.")

    config.require_env("MISTRAL_API_KEY")

    if args.batch:
        pdfs = sorted(config.PROGRAMMES_DIR.glob("*.pdf"))
        todo = [p for p in pdfs if args.force or not p.with_suffix(".md").exists()]
        skipped = len(pdfs) - len(todo)
        if skipped:
            print(f"  [skip] {skipped} PDF déjà convertis (--force pour reconvertir)")
        if not todo:
            print("Rien à faire.")
            return 0
        if args.dry_run:
            for p in todo:
                print(f"  [dry]  {p.name} → {p.with_suffix('.md').name}")
            return 0
        client = _client()
        errors = 0
        for p in todo:
            try:
                print(f"{p.name} → {p.with_suffix('.md').name} ({args.model})")
                p.with_suffix(".md").write_text(
                    ocr_pdf(p, model=args.model, client=client), encoding="utf-8"
                )
            except Exception as exc:
                print(f"  ERREUR : {exc}")
                errors += 1
        return 0 if errors == 0 else 1

    # Mode fichier unique.
    sortie = args.sortie or args.source.with_suffix(".md")
    if args.dry_run:
        print(f"  [dry]  {args.source.name} → {sortie.name}")
        return 0
    print(f"{args.source.name} → {sortie.name} ({args.model})")
    sortie.write_text(ocr_pdf(args.source, model=args.model), encoding="utf-8")
    print(f"écrit : {sortie}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
