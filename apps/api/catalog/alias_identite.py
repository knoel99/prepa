"""Alias d'identité (X / X-ENS, HEC → BCE) : une clé R2 ancienne pointe la fiche canonique.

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
    # Concours « HEC » 2025 → banque BCE, école conceptrice dans la matière
    # (`docs/PLAN-BANQUES.md` § 2.2). Les objets R2 `annales/hec/ecg/…` restent où ils
    # sont et nourrissent la fiche BCE ; les fiches HEC, vidées, sont supprimées par
    # la migration `0014_suppression_fiches_hec` (liste figée, vérifiée contre cette
    # table). Le management (HEC Paris) est une épreuve de la voie technologique : ECT.
    # Seule la session 2025 a existé sous ce nom.
    ("hec", "ecg", "maths-approfondies"): ("bce", "ecg", "maths-approfondies-essec-hec"),
    ("hec", "ecg", "maths-2-approfondies"): ("bce", "ecg", "maths-2-approfondies-escp-hec"),
    ("hec", "ecg", "maths-appliquees"): ("bce", "ecg", "maths-appliquees-essec-hec"),
    ("hec", "ecg", "maths-2-appliquees"): ("bce", "ecg", "maths-2-appliquees-essec"),
    ("hec", "ecg", "culture-generale"): ("bce", "ecg", "culture-generale-emlyon-hec"),
    ("hec", "ecg", "esh"): ("bce", "ecg", "esh-essec-hec"),
    ("hec", "ecg", "hggmc"): ("bce", "ecg", "hggmc-essec"),
    ("hec", "ecg", "synthese-de-textes"): ("bce", "ecg", "synthese-de-textes-escp-hec"),
    ("hec", "ecg", "management"): ("bce", "ect", "management-hec"),
}


def identite_canonique(concours: str, filiere: str, matiere: str) -> tuple[str, str, str]:
    """Identité catalogue après alias. Inchangée si absente de la table."""
    return ALIAS_IDENTITE.get((concours, filiere, matiere), (concours, filiere, matiere))


def est_source_alias(concours: str, filiere: str, matiere: str) -> bool:
    """Vrai si cette identité est une clé d'alias (ancienne fiche à ne plus créer)."""
    return (concours, filiere, matiere) in ALIAS_IDENTITE


def libelles_canoniques(
    concours: str, filiere: str, matiere: str, annee: int
) -> tuple[str, str, str]:
    """Libellés de la fiche canonique d'une épreuve lue en libellés (méta, dossier local).

    Même table que la synchro R2 : une méta ou un dossier « HEC » 2025 nourrit la fiche
    BCE, jamais une fiche HEC (supprimée par la migration 0014). Libellés officiels du
    registre pour la cible, sinon ses segments. Inchangés hors alias.
    """
    from bellecopie.corpus.index import _slugify
    from catalog.libelles_registre import libelles_officiels

    cible = ALIAS_IDENTITE.get((_slugify(concours), _slugify(filiere), _slugify(matiere)))
    if cible is None:
        return concours, filiere, matiere
    return libelles_officiels(*cible, int(annee)) or cible
