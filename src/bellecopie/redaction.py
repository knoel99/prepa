"""Épreuves rédactionnelles : quel gabarit de corrigé, de prompt et de barème.

Module pur, sans import du reste du paquet (le script autonome
`scripts/verifier_corriges.py` le charge aussi). Une seule question : à partir du
libellé ou du code de la matière, l'épreuve est-elle une **dissertation**, une **synthèse**
(note, étude ou synthèse de textes, contraction, résumé de texte), une **étude de cas**, ou
une épreuve à questions numérotées (`None`) ?

La table est **locale** et volontairement fermée : elle ne dépend pas des codes matière
de `corpus.millesime` ni des filières de `catalog.filieres`, qui évoluent par ailleurs.
Règle, dans l'ordre :

1. le libellé normalisé (minuscules, sans accents, ponctuation → espace) est cherché
   tel quel dans `CODES` (codes courts : `esh`, `hggmc`, `culture-generale`…) ;
2. sinon, chaque motif de `MOTIFS` est cherché comme suite de mots entiers ;
3. sinon : `None` (gabarit à questions, inchangé).

Exclusions assumées : français, philosophie, « Rédaction », « Composition française »,
« Humanités » et les langues vivantes restent hors table. Ce sont des épreuves mixtes
(résumé + dissertation, version + essai) déjà couvertes par la règle « épreuves
littéraires » du gabarit à questions (docs/CORRIGES.md), et des corrigés publiés en
dépendent. « Économie-droit » (ECT) mêle questions et développement : hors table tant
qu'aucun sujet n'a été lu.

Doctrine : docs/CORRIGES.md, section « Épreuves rédactionnelles » ; barème :
docs/BAREME-DISSERTATION.md.
"""

from __future__ import annotations

import re
import unicodedata

DISSERTATION = "dissertation"
SYNTHESE = "synthese"
ETUDE_DE_CAS = "etude_de_cas"

#: Genres dont le corrigé suit le gabarit rédactionnel (pas de questions numérotées).
GABARITS_REDACTIONNELS = (DISSERTATION, SYNTHESE)

#: Code ou libellé exact (normalisé) → genre.
CODES: dict[str, str | None] = {
    "esh": DISSERTATION,
    "hggmc": DISSERTATION,
    "hgg": DISSERTATION,
    "culture generale": DISSERTATION,
    "francais et culture generale": None,  # Concours cycle master : résumé puis commentaire.
    "cg": DISSERTATION,
    "synthese": SYNTHESE,
    "note de synthese": SYNTHESE,
    "management": ETUDE_DE_CAS,
}

#: Suites de mots (normalisées) cherchées dans le libellé, la plus longue d'abord.
MOTIFS: tuple[tuple[str, str], ...] = (
    ("economie sociologie et histoire", DISSERTATION),
    ("economie sociologie histoire", DISSERTATION),
    ("histoire geographie et geopolitique", DISSERTATION),
    ("histoire geographie geopolitique", DISSERTATION),
    ("culture generale", DISSERTATION),
    # INSP (note de réflexion) et IEP : dissertation sur une question d'ordre général.
    ("question contemporaine", DISSERTATION),
    ("questions contemporaines", DISSERTATION),
    ("geopolitique", DISSERTATION),
    ("esh", DISSERTATION),
    ("hggmc", DISSERTATION),
    ("note de synthese", SYNTHESE),
    ("etude de synthese", SYNTHESE),
    ("synthese de textes", SYNTHESE),
    ("synthese de documents", SYNTHESE),
    ("contraction de texte", SYNTHESE),
    # Résumé de texte (BCE ECT ICN-ISC, ECRICOME ECG) : une synthèse d'un seul document,
    # même contrainte de longueur en mots (docs/CORRIGES.md, « Résumé de texte »).
    ("resume de texte", SYNTHESE),
    # Pas de motif « synthese » seul : « synthèse » d'une matière de chimie n'en est pas une.
    # Agrégation d'économie et gestion : une dissertation dont le sujet est le management,
    # pas l'étude de cas de la BCE (cherchée avant le motif « management » seul).
    ("dissertation portant sur le management", DISSERTATION),
    ("management", ETUDE_DE_CAS),
    ("sciences de gestion", ETUDE_DE_CAS),
)


def normaliser(libelle: str) -> str:
    """`« Étude et synthèse de textes »` → `etude et synthese de textes`."""
    sans_accents = "".join(
        c for c in unicodedata.normalize("NFD", libelle) if unicodedata.category(c) != "Mn"
    )
    return " ".join(re.sub(r"[^a-z0-9]+", " ", sans_accents.lower()).split())


def genre_epreuve(matiere: str | None) -> str | None:
    """Genre rédactionnel de la matière (`dissertation`, `synthese`, `etude_de_cas`) ou None."""
    cle = normaliser(matiere or "")
    if not cle:
        return None
    if cle in CODES:
        return CODES[cle]
    mots = f" {cle} "
    for motif, genre in MOTIFS:
        # L'épreuve Agro-Véto « analyse et synthèse de documents techniques » n'est pas
        # la synthèse de documents du DALF : elle reste un sujet à questions.
        if motif == "synthese de documents" and "analyse et synthese de documents" in cle:
            continue
        if f" {motif} " in mots:
            return genre
    return None


#: Synthèses d'un seul texte : le prompt demande un résumé qui suit l'ordre du texte.
MOTIFS_RESUME = ("resume de texte", "contraction de texte")


def est_resume(matiere: str | None) -> bool:
    """Vrai pour un résumé (ou une contraction) de texte : gabarit synthèse, un seul texte."""
    mots = f" {normaliser(matiere or '')} "
    return any(f" {motif} " in mots for motif in MOTIFS_RESUME)


def gabarit_corrige(matiere: str | None) -> str:
    """Gabarit attendu du corrigé : `dissertation`, `synthese` ou `questions`.

    L'étude de cas (management) garde le gabarit à questions : ses dossiers sont
    numérotés (rapport BCE 2025, Management et sciences de gestion).
    """
    genre = genre_epreuve(matiere)
    return genre if genre in GABARITS_REDACTIONNELS else "questions"


def est_redactionnelle(matiere: str | None) -> bool:
    """Vrai pour une dissertation, une synthèse ou une étude de cas."""
    return genre_epreuve(matiere) is not None
