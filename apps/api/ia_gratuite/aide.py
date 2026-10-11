"""Extrait borné pour une demande d'aide.

Une épreuve, un document. Le catalogue n'est pas parcouru. Le texte envoyé
au modèle est tronqué avant l'appel.
"""

from __future__ import annotations

import re
from pathlib import Path

from catalog.document_store import CleInvalide, normaliser_cle
from catalog.models import ExamContext, GeneratedCopy
from django.conf import settings
from django.db.models.functions import Substr

from .client import ReponseGratuite, completer

CIBLE_CORRIGE = "corrige"
CIBLE_QUESTION = "question"
CIBLES = (CIBLE_CORRIGE, CIBLE_QUESTION)
DEMANDE_MAX = 2_000
# Lecture disque ou SQL, puis envoi. Deux plafonds : on ne garde pas le fichier entier.
_LECTURE_MAX = 24_000
_ENVOI_MAX = 6_000
_JETONS = 800
_ANCRE = re.compile(r"^[0-9]{1,2}[a-z]?$")
_LIGNE_QUESTION = re.compile(r"(?i)^(?:#{1,3}\s*|\*\*)?question\s+([0-9]{1,2}[a-z]?)\b")

_SYSTEME = (
    "Tu expliques une difficulté de concours à un élève de classe préparatoire. "
    "Tu réponds en français, en Markdown, formules en LaTeX. "
    "Tu décris la démarche et le point de cours. "
    "Tu ne rédiges pas la copie à la place de l'élève."
)


class DocumentAideAbsent(Exception):
    """L'épreuve ou le texte demandé n'est pas là. Message montrable."""


def ancre_valide(valeur: str) -> str:
    """Ancre normalisée, ou chaîne vide si absente. Invalide : lève ValueError."""
    propre = valeur.strip().lower()
    if not propre:
        return ""
    if propre.startswith("question"):
        propre = propre.removeprefix("question").strip()
    if not _ANCRE.match(propre):
        raise ValueError("Numéro de question invalide.")
    return propre


def extrait(texte: str, ancre: str, plafond: int = _ENVOI_MAX) -> str:
    """La question demandée, sinon le début du texte. Toujours borné."""
    borne = texte[:_LECTURE_MAX]
    if not ancre:
        return borne[:plafond].strip()
    lignes = borne.splitlines()
    debut = None
    for indice, ligne in enumerate(lignes):
        trouve = _LIGNE_QUESTION.match(ligne.strip().replace("**", ""))
        if trouve and trouve.group(1).lower() == ancre:
            debut = indice
            break
    if debut is None:
        return borne[:plafond].strip()
    fin = len(lignes)
    for indice in range(debut + 1, len(lignes)):
        ligne = lignes[indice].strip().replace("**", "")
        if _LIGNE_QUESTION.match(ligne):
            fin = indice
            break
    morceau = "\n".join(lignes[debut:fin]).strip()
    return (morceau or borne)[:plafond]


def _lire_prefixe(chemin: str) -> str | None:
    if not (chemin or "").strip():
        return None
    try:
        cle = normaliser_cle(chemin)
    except CleInvalide:
        return None
    if Path(cle).suffix.lower() not in {".md", ".markdown"}:
        return None
    fichier = Path(settings.BELLECOPIE_DOCUMENTS_DIR) / cle
    try:
        if fichier.is_file():
            with fichier.open("r", encoding="utf-8", errors="replace") as flux:
                texte = flux.read(_LECTURE_MAX)
            return texte if texte.strip() else None
    except OSError:
        return None
    from catalog.markdown_fiche import lire_markdown

    texte = lire_markdown(chemin)
    if not texte:
        return None
    return texte[:_LECTURE_MAX]


def _epreuve(slug: str) -> ExamContext:
    epreuve = (
        ExamContext.objects.filter(slug=slug)
        .only("id", "slug", "concours", "filiere", "matiere", "annee", "chemin_sujet_md")
        .first()
    )
    if epreuve is None:
        raise DocumentAideAbsent("Épreuve inconnue.")
    return epreuve


def _texte_corrige(epreuve: ExamContext) -> str:
    morceau = (
        GeneratedCopy.objects.filter(
            epreuve_id=epreuve.pk,
            published=True,
            avec_rapport_jury=True,
        )
        .annotate(_morceau=Substr("contenu", 1, _LECTURE_MAX))
        .order_by("id")
        .values_list("_morceau", flat=True)
        .first()
    )
    if not isinstance(morceau, str) or not morceau.strip():
        raise DocumentAideAbsent("Cette épreuve n'a pas de corrigé en texte.")
    return morceau


def _texte_sujet(epreuve: ExamContext) -> str:
    texte = _lire_prefixe(epreuve.chemin_sujet_md)
    if not texte:
        raise DocumentAideAbsent("Le sujet n'est pas disponible en texte sur ce site.")
    return texte


def expliquer(*, slug: str, cible: str, ancre: str, demande: str, compte: str) -> ReponseGratuite:
    """Explication. ``demande`` est déjà bornée par la vue."""
    epreuve = _epreuve(slug)
    if cible == CIBLE_CORRIGE:
        source = _texte_corrige(epreuve)
        libelle = "corrigé"
    elif cible == CIBLE_QUESTION:
        source = _texte_sujet(epreuve)
        libelle = "question du sujet"
    else:
        raise DocumentAideAbsent("Cible inconnue.")
    passage = extrait(source, ancre)
    if not passage:
        raise DocumentAideAbsent("Le passage demandé est vide.")
    utilisateur = (
        f"Concours : {epreuve.concours}\n"
        f"Filière : {epreuve.filiere}\n"
        f"Matière : {epreuve.matiere}\n"
        f"Année : {epreuve.annee}\n"
        f"Cible : {libelle}\n"
        f"Question visée : {ancre or 'non précisée'}\n\n"
        f"Extrait :\n{passage}\n\n"
        f"Question de l'élève :\n{demande.strip()}\n"
    )
    return completer(systeme=_SYSTEME, utilisateur=utilisateur, compte=compte, jetons=_JETONS)
