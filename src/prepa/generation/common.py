"""Petits utilitaires partagés par le moteur de production (corrigés et sujets)."""

from __future__ import annotations

import re


def extract(tag: str, text: str) -> str | None:
    """Récupère le contenu d'une balise <tag>...</tag> (None si absente)."""
    m = re.search(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL)
    return m.group(1).strip() if m else None
