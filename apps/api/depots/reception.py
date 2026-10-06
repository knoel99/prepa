"""Lecture d'un dépôt : texte collé, fichier Markdown, ou PDF.

La voie expert est refusée : l'interface la montre comme à venir, elle ne
crée pas de ligne qui ne sera jamais notée.
"""

from __future__ import annotations

from pathlib import Path

from catalog.corpus_v1 import filtrer_v1
from catalog.models import ExamContext
from catalog.views import epreuve_par_slug
from django.http import Http404
from rest_framework.exceptions import ValidationError

from .models import (
    CONTENU_MAX,
    CONTENU_MIN,
    FORMAT_MARKDOWN,
    FORMAT_PDF,
    NOM_FICHIER_MAX,
    PDF_MAX_OCTETS,
    VOIE_EXPERT,
    VOIE_IA,
)
from .pdf_texte import PdfIllisible, extraire_texte_pdf

_SUFFIXES_TEXTE = {".md", ".markdown", ".txt"}


class Saisie:
    def __init__(self, epreuve: ExamContext, contenu: str, format_source: str, nom_fichier: str):
        self.epreuve = epreuve
        self.contenu = contenu
        self.format_source = format_source
        self.nom_fichier = nom_fichier


def _chaine(valeur: object) -> str | None:
    if isinstance(valeur, str):
        return valeur
    return None


def valider_texte(texte: str) -> str:
    propre = texte.replace("\x00", "").strip()
    if len(propre) < CONTENU_MIN:
        raise ValidationError(
            {"contenu": f"La copie doit contenir au moins {CONTENU_MIN} caractères."}
        )
    if len(propre) > CONTENU_MAX:
        raise ValidationError({"contenu": f"La copie dépasse {CONTENU_MAX} caractères."})
    return propre


def _nom_fichier(nom: str) -> str:
    base = Path(nom or "copie").name.replace("\x00", "").strip()
    if not base or base in {".", ".."}:
        return "copie"
    return base[:NOM_FICHIER_MAX]


def _lire_fichier(fichier) -> tuple[str, str, str]:
    nom = _nom_fichier(getattr(fichier, "name", "") or "copie")
    taille = getattr(fichier, "size", None)
    if isinstance(taille, int) and taille > PDF_MAX_OCTETS:
        raise ValidationError({"fichier": "Le fichier dépasse 8 Mo."})
    donnees = fichier.read()
    if not isinstance(donnees, (bytes, bytearray)):
        raise ValidationError({"fichier": "Fichier illisible."})
    donnees = bytes(donnees)
    if len(donnees) > PDF_MAX_OCTETS:
        raise ValidationError({"fichier": "Le fichier dépasse 8 Mo."})
    suffixe = Path(nom).suffix.lower()
    type_contenu = (getattr(fichier, "content_type", "") or "").split(";", 1)[0].strip().lower()
    est_pdf = suffixe == ".pdf" or type_contenu == "application/pdf" or donnees.startswith(b"%PDF")
    if est_pdf:
        try:
            return extraire_texte_pdf(donnees), FORMAT_PDF, nom
        except PdfIllisible as exc:
            raise ValidationError({"fichier": exc.message}) from exc
    if suffixe not in _SUFFIXES_TEXTE and type_contenu not in {"text/plain", "text/markdown"}:
        raise ValidationError({"fichier": "Joignez un Markdown (.md, .txt) ou un PDF."})
    if b"\x00" in donnees:
        raise ValidationError({"fichier": "Le fichier texte doit être en UTF-8."})
    try:
        texte = donnees.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValidationError({"fichier": "Le fichier texte doit être en UTF-8."}) from exc
    return valider_texte(texte), FORMAT_MARKDOWN, nom


def _epreuve(slug: str) -> ExamContext:
    propre = slug.strip()
    if not propre or len(propre) > 160:
        raise ValidationError({"epreuve_slug": "Indiquez l'épreuve du catalogue."})
    epreuve = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), propre)
    if epreuve is None:
        raise Http404("épreuve inconnue")
    return epreuve


def lire_saisie(request) -> Saisie:
    """Texte et épreuve canonique. Lève `ValidationError` ou `Http404`."""
    donnees = request.data
    voie = _chaine(donnees.get("voie") if hasattr(donnees, "get") else None)
    if voie is None:
        voie = VOIE_IA
    voie = voie.strip().lower()
    if not voie:
        voie = VOIE_IA
    if voie == VOIE_EXPERT:
        raise ValidationError(
            {"voie": ("La correction par un expert humain arrive bientôt. Choisissez la voie IA.")}
        )
    if voie != VOIE_IA:
        raise ValidationError({"voie": "Voie de correction inconnue."})

    epreuve_brute = _chaine(donnees.get("epreuve_slug") if hasattr(donnees, "get") else None)
    if epreuve_brute is None:
        raise ValidationError({"epreuve_slug": "Indiquez l'épreuve du catalogue."})
    epreuve = _epreuve(epreuve_brute)

    fichier = request.FILES.get("fichier") if hasattr(request, "FILES") else None
    if fichier is not None and getattr(fichier, "size", 0) == 0:
        fichier = None
    contenu_brut = _chaine(donnees.get("contenu") if hasattr(donnees, "get") else None)
    a_texte = bool(contenu_brut and contenu_brut.strip())
    if fichier is not None and a_texte:
        raise ValidationError({"fichier": "Envoyez le texte ou un fichier, pas les deux."})
    if fichier is not None:
        contenu, format_source, nom = _lire_fichier(fichier)
        return Saisie(epreuve, contenu, format_source, nom)
    if not a_texte or contenu_brut is None:
        raise ValidationError({"contenu": "Collez la copie ou joignez un fichier."})
    return Saisie(epreuve, valider_texte(contenu_brut), FORMAT_MARKDOWN, "")
