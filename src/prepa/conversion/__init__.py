"""Package conversion : PDF → Markdown pour l'injection LLM, appelable à la volée.

`to_markdown(pdf)` est mémoïsé (réutilise le .md jumeau s'il est à jour) ; il est
invoqué par corpus.millesime et par toute couche qui veut injecter un document long
en texte plutôt qu'en bloc PDF.
"""

from __future__ import annotations

from .ocr import ocr_pdf, to_markdown

__all__ = ["to_markdown", "ocr_pdf"]
