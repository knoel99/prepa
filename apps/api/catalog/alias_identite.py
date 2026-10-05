"""Alias d'identité X / X-ENS : une clé R2 mal préfixée pointe la fiche canonique.

Les objets R2 restent où ils sont. Seule l'identité catalogue (concours, filière,
matière) est réécrite avant création ou rattachement de fiche. Les redirections
d'anciens slugs réutilisent la même table.
"""

from __future__ import annotations

# (concours, filière, matière) lus dans le chemin → identité canonique catalogue.
ALIAS_IDENTITE: dict[tuple[str, str, str], tuple[str, str, str]] = {
    ("x-ens", "mp", "maths-b"): ("x", "mp", "maths-b"),
    ("x-ens", "pc", "physique-a"): ("x", "pc", "physique-a"),
    ("x-ens", "pc", "maths"): ("x-ens", "pc", "maths-pc"),
}


def identite_canonique(concours: str, filiere: str, matiere: str) -> tuple[str, str, str]:
    """Identité catalogue après alias. Inchangée si absente de la table."""
    return ALIAS_IDENTITE.get((concours, filiere, matiere), (concours, filiere, matiere))


def est_source_alias(concours: str, filiere: str, matiere: str) -> bool:
    """Vrai si cette identité est une clé d'alias (ancienne fiche à ne plus créer)."""
    return (concours, filiere, matiere) in ALIAS_IDENTITE
