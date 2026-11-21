"""Libellé lisible d'une matière restée au format slug (``chimie-a``, ``maths-pc``).

Même règle que ``libelleMatiere`` du front : espaces, capitale initiale, lettre
d'épreuve et sigle de filière en capitales. Un nom déjà rédigé passe tel quel.
"""

from __future__ import annotations

import re

_SIGLES = frozenset(
    {
        "mp",
        "mpi",
        "pc",
        "psi",
        "pt",
        "tsi",
        "tpc",
        "bcpst",
        "tb",
        "ecg",
        "ect",
        "lv1",
        "lv2",
        "esh",
        "hggmc",
        "svt",
        "si",
    }
)

# Identifiants dont le repli mot à mot est faux : accents perdus par le slug, ou
# tirets vides (`physique-b---chimie`).
_EXCEPTIONS: dict[str, str] = {
    "composition-francaise": "Composition française",
    "culture-generale": "Culture générale",
    "francais": "Français",
    "francais-a": "Français A",
    "francais-b": "Français B",
    "francais-philosophie": "Français philosophie",
    "genie-civil": "Génie civil",
    "geologie": "Géologie",
    "humanites": "Humanités",
    "informatique-et-modelisation": "Informatique et modélisation",
    "maths-2-appliquees": "Maths 2 appliquées",
    "maths-appliquees": "Maths appliquées",
    "methodes-de-calcul-et-raisonnement": "Méthodes de calcul et raisonnement",
    "modelisation": "Modélisation",
    "modelisation-de-systemes-physiques-ou-chimiques": (
        "Modélisation de systèmes physiques ou chimiques"
    ),
    "modelisation-et-ingenierie-numerique": "Modélisation et ingénierie numérique",
    "modelisation-mathematique-et-informatique": "Modélisation mathématique et informatique",
    "physique-b---chimie": "Physique B – Chimie",
    "physique-b---thermodynamique": "Physique B – Thermodynamique",
    "redaction": "Rédaction",
    "synthese-de-textes": "Synthèse de textes",
}

_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def _mot(mot: str, indice: int) -> str:
    if len(mot) == 1 or mot in _SIGLES:
        return mot.upper()
    return mot[0].upper() + mot[1:] if indice == 0 else mot


def libelle_matiere(matiere: str) -> str:
    """``Chimie A`` pour ``chimie-a`` ; ``Maths A`` reste ``Maths A``."""
    exception = _EXCEPTIONS.get(matiere)
    if exception:
        return exception
    if not _SLUG.fullmatch(matiere or ""):
        return matiere
    return " ".join(_mot(mot, indice) for indice, mot in enumerate(matiere.split("-")))
