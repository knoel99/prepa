"""PDF déposé → texte, en local.

`pypdf` lit la couche texte. Pas d'OCR : un scan sans texte est refusé, avec
un message qui renvoie vers le collage. L'extra `web` installe `pypdf` pour
que le process API (Render : `pip install -e '.[web]'`) puisse lire un PDF
sans l'extra `ocr` ni la clé Mistral.
"""

from __future__ import annotations

from io import BytesIO

from .models import CONTENU_MAX, CONTENU_MIN, PDF_MAX_OCTETS, PDF_MAX_PAGES


class PdfIllisible(Exception):
    """Le PDF ne donne pas un texte de copie. `message` est montré à l'élève."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


def extraire_texte_pdf(donnees: bytes) -> str:
    """Texte des pages, paragraphes séparés par une ligne vide."""
    if len(donnees) > PDF_MAX_OCTETS:
        raise PdfIllisible("Ce PDF dépasse 8 Mo.")
    if not donnees.startswith(b"%PDF"):
        raise PdfIllisible("Le fichier n'est pas un PDF.")
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise PdfIllisible(
            "La lecture PDF n'est pas disponible sur ce serveur. Collez le texte."
        ) from exc
    try:
        lecteur = PdfReader(BytesIO(donnees), strict=False)
    except Exception as exc:
        raise PdfIllisible("Ce PDF n'a pas pu être lu.") from exc
    if getattr(lecteur, "is_encrypted", False):
        try:
            ouvert = lecteur.decrypt("")
        except Exception as exc:
            raise PdfIllisible(
                "Ce PDF est protégé. Collez le texte, ou exportez-le sans mot de passe."
            ) from exc
        if ouvert == 0:
            raise PdfIllisible(
                "Ce PDF est protégé. Collez le texte, ou exportez-le sans mot de passe."
            )
    pages = lecteur.pages
    if len(pages) == 0:
        raise PdfIllisible("Ce PDF ne contient aucune page.")
    if len(pages) > PDF_MAX_PAGES:
        raise PdfIllisible(f"Ce PDF dépasse {PDF_MAX_PAGES} pages.")
    morceaux: list[str] = []
    for page in pages:
        try:
            extrait = page.extract_text() or ""
        except Exception as exc:
            raise PdfIllisible("Ce PDF n'a pas pu être lu.") from exc
        propre = extrait.replace("\x00", "").strip()
        if propre:
            morceaux.append(propre)
    texte = "\n\n".join(morceaux).strip()
    if len(texte) < CONTENU_MIN:
        raise PdfIllisible("Ce PDF ne contient pas assez de texte extractible. Collez le Markdown.")
    if len(texte) > CONTENU_MAX:
        raise PdfIllisible("Le texte extrait dépasse la taille admise.")
    return texte
