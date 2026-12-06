"""Alias d'identité (X / X-ENS, HEC → BCE, doublons de corrigés) : une clé R2 ancienne
pointe la fiche canonique.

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


# Corrigés publiés sous d'autres libellés que ceux du registre (méta du dépôt public) :
# la publication recalcule la clé `corriges/<slug>/` depuis ces libellés, et la synchro
# créait pour elle une fiche sans sujet ni rapport, la fiche du registre restant sans
# corrigé. Les méta sont alignées (knoel99/corriges-concours#950 et #951) ; les anciennes
# clés restent sur R2 et nourrissent la fiche du registre. La migration
# `0019_suppression_doublons_corriges` supprime les doublons (liste figée, vérifiée contre
# cette table) et le front redirige leurs adresses (`apps/web/src/lib/redirections.ts`).
ALIAS_DOUBLONS_CORRIGES = {
    # Agro-Véto BCPST : l'épreuve de SVT du registre, sous ses intitulés de session.
    **{
        ("agro-veto", "bcpst", matiere, annee): ("agro-veto", "bcpst", "svt")
        for matiere, annees in (
            ("svt-sur-documents", (2016, 2017, 2018)),
            ("sciences-de-la-vie-et-de-la-terre", (2019, 2020, 2021)),
        )
        for annee in annees
    },
    # Session de l'ENS de Cachan, archivée par l'ENS Rennes (registre).
    **{
        ("ens-de-cachan", "d1", matiere, annee): ("ens-rennes", "d1", matiere)
        for annee in (2012, 2013)
        for matiere in (
            "composition-dordre-economique",
            "droit-civil",
            "droit-commercial",
            "droit-public",
        )
    },
    ("ccinp", "pc", "mathematiques", 2024): ("ccinp", "pc", "maths"),
    **{
        ("ccinp", "psi", "sciences-industrielles-de-lingenieur", annee): (
            "ccinp",
            "psi",
            "sciences-industrielles",
        )
        for annee in (2024, 2025)
    },
    **{
        cle: cible
        for annee in (2024, 2025)
        for cle, cible in (
            (
                ("centralesupelec", "mpi", "physique-chimie-2", annee),
                ("centrale-supelec", "mpi", "physique-chimie-2"),
            ),
            (
                ("centrale-supelec", "pc", "mathematiques-1", annee),
                ("centrale-supelec", "pc", "maths-1"),
            ),
            (
                ("centrale-supelec", "pc", "mathematiques-2", annee),
                ("centrale-supelec", "pc", "maths-2"),
            ),
            (
                ("centralesupelec", "pc", "physique-2", annee),
                ("centrale-supelec", "pc", "physique-2"),
            ),
        )
    },
}


# En 2010, les fichiers historiquement rangés sous « Informatique A X-ENS »
# sont les deux originaux des trois ENS. L’X proposait une composition distincte.
# Les deux cahiers de mathématiques de la même session portent uniquement l’X.
ALIAS_PAR_SESSION = {
    ("x-ens", "mp", "physique", 2010): ("ens", "mp", "physique-mpi"),
    ("x-ens", "mp", "informatique-a", 2010): ("ens", "mp", "informatique"),
    ("x-ens", "mp", "maths-a", 2010): ("x", "mp", "premiere-composition-de-mathematiques"),
    ("x-ens", "mp", "maths-b", 2010): ("x", "mp", "deuxieme-composition-de-mathematiques"),
    ("x", "mp", "maths-b", 2010): ("x", "mp", "deuxieme-composition-de-mathematiques"),
    **ALIAS_DOUBLONS_CORRIGES,
}


def identite_canonique(
    concours: str, filiere: str, matiere: str, annee: int | None = None
) -> tuple[str, str, str]:
    """Identité catalogue après résolution des alias de session et des alias permanents."""
    identite = (concours, filiere, matiere)
    return ALIAS_PAR_SESSION.get((*identite, annee)) or ALIAS_IDENTITE.get(identite, identite)


def est_source_alias(concours: str, filiere: str, matiere: str, annee: int | None = None) -> bool:
    return identite_canonique(concours, filiere, matiere, annee) != (concours, filiere, matiere)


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

    identite = (_slugify(concours), _slugify(filiere), _slugify(matiere))
    cible = identite_canonique(*identite, annee)
    if cible == identite:
        return concours, filiere, matiere
    return libelles_officiels(*cible, int(annee)) or cible
