"""Filières simples, et listes qui en réunissent plusieurs sur un seul sujet.

Une liste (``mp-mpi-pc-psi-tpc-tsi``) n'est pas une filière du catalogue.
Le fichier unique reste sous la première filière simple du segment.
Les autres lignes ne font que référencer cette clé.
"""

from __future__ import annotations

import re

# Du plus long au plus court : le découpage s'arrête à un tiret ou à la fin.
_CONNUES: tuple[str, ...] = (
    "bcpst",
    "mpi",
    "psi",
    "tpc",
    "tsi",
    "ats",
    "ecg",
    "ect",
    "mp",
    "pc",
    "pt",
    "tb",
)

LIBELLES: dict[str, str] = {
    "mp": "MP",
    "pc": "PC",
    "psi": "PSI",
    "mpi": "MPI",
    "pt": "PT",
    "tsi": "TSI",
    "tpc": "TPC",
    "tb": "TB",
    "ats": "ATS",
    "bcpst": "BCPST",
    "ecg": "ECG",
    "ect": "ECT",
    "maths": "Maths",
    "physique": "Physique",
    "chimie": "Chimie",
    "lycee": "Lycée",
    "externe": "Externe",
    "1a": "1A",
    "bl": "BL",
    "al": "AL",
    "auditeurs": "Auditeurs",
}


def decouper_liste(segment: str) -> tuple[str, ...] | None:
    """Sigles simples si ``segment`` n'est qu'une liste, sinon ``None``.

    ``mp`` reste une filière simple (``None``). ``mp-mpi`` donne
    ``("mp", "mpi")``. Un morceau inconnu (``mp-info``) n'est pas une liste.
    """
    reste = (segment or "").strip().lower()
    if not reste:
        return None
    trouvees: list[str] = []
    while reste:
        if reste.startswith("-"):
            return None
        match = next(
            (
                filiere
                for filiere in _CONNUES
                if reste == filiere or reste.startswith(f"{filiere}-")
            ),
            None,
        )
        if match is None:
            return None
        trouvees.append(match)
        reste = reste[len(match) :]
        if reste.startswith("-"):
            reste = reste[1:]
            if not reste:
                return None
    if len(trouvees) < 2:
        return None
    return tuple(trouvees)


# Segment inconnu court et en minuscules (`lv1`, `info`) : un sigle, mis en capitales.
_SIGLE_INCONNU = re.compile(r"[a-z0-9]{1,5}")


def _libelle_morceau(morceau: str) -> str:
    connu = LIBELLES.get(morceau.lower())
    if connu is not None:
        return connu
    return morceau.upper() if _SIGLE_INCONNU.fullmatch(morceau) else morceau


def libelle_filiere(segment: str) -> str:
    """Graphie du menu, même règle que ``libelleFiliere`` du front.

    Un sigle connu garde sa casse, un segment court en minuscules passe en
    capitales ; une filière en toutes lettres (« Inspecteur externe ») reste telle quelle.
    """
    morceaux = [morceau for morceau in (segment or "").strip().split("-") if morceau]
    if not morceaux:
        return (segment or "").strip()
    return "-".join(_libelle_morceau(morceau) for morceau in morceaux)


def retient_filiere(stockee: str, demandees: tuple[str, ...]) -> bool:
    """Vrai si le libellé simple, ou une partie d'une liste de sigles, est demandé.

    MP retient ``mp`` et ``mp-mpi``. MP ne retient pas ``mp-info``.
    """
    if not demandees:
        return True
    liste = decouper_liste(stockee)
    presentes = [LIBELLES[sigle] for sigle in liste] if liste else [libelle_filiere(stockee)]
    voulus = {libelle_filiere(demande).casefold() for demande in demandees}
    return any(presente.casefold() in voulus for presente in presentes)


def est_simple(segment: str) -> bool:
    """Vrai pour un sigle du catalogue, pas pour une liste."""
    return (segment or "").strip().lower() in LIBELLES


def filiere_canonique(segment: str) -> str:
    """Première filière simple d'une liste, sinon le segment tel quel, en minuscules."""
    liste = decouper_liste(segment)
    if liste:
        return liste[0]
    return (segment or "").strip().lower()


def identites_par_filiere(
    concours: str, filiere: str, matiere: str, annee: int
) -> list[tuple[str, str, str, int, str]]:
    """``(concours, filière, matière, année, slug)`` de chaque fiche par filière.

    Une épreuve commune (``MP-MPI-PC-PSI``) donne une identité par sigle simple, au
    libellé du menu (``MP``…) ; une filière simple donne la sienne, libellé inchangé.
    Jamais de fiche composite : même découpage que la synchro R2 et ``ingest_catalog
    --fiches-par-filiere``.
    """
    from bellecopie.corpus.index import _slugify
    from bellecopie.corpus.index import slug as canonical_slug

    annee = int(annee)
    liste = decouper_liste(_slugify(str(filiere or "")))
    filieres = [LIBELLES[f] for f in liste] if liste else [filiere]
    return [
        (concours, f, matiere, annee, canonical_slug(concours, f, matiere, annee)) for f in filieres
    ]


def slugs_par_filiere(ep: dict) -> list[str]:
    """Slugs des fiches par filière d'une épreuve commune (vide si filière simple)."""
    from bellecopie.corpus.index import _slugify

    if not decouper_liste(_slugify(str(ep.get("filiere") or ""))):
        return []
    identites = identites_par_filiere(ep["concours"], ep["filiere"], ep["matiere"], ep["annee"])
    return [identite[4] for identite in identites]
