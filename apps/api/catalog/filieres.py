"""Filières simples, et listes qui en réunissent plusieurs sur un seul sujet.

Une liste (``mp-mpi-pc-psi-tpc-tsi``) n'est pas une filière du catalogue.
Le fichier unique reste sous la première filière simple du segment.
Les autres lignes ne font que référencer cette clé.
"""

from __future__ import annotations

# Du plus long au plus court : le découpage s'arrête à un tiret ou à la fin.
_CONNUES: tuple[str, ...] = (
    "bcpst",
    "mpi",
    "psi",
    "tpc",
    "tsi",
    "ats",
    "ecg",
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


def libelle_filiere(segment: str) -> str:
    """Graphie du menu. Un sigle connu garde sa casse, le reste passe en capitales."""
    morceaux = [morceau for morceau in (segment or "").strip().split("-") if morceau]
    if not morceaux:
        return (segment or "").strip()
    return "-".join(LIBELLES.get(morceau.lower(), morceau.upper()) for morceau in morceaux)


def retient_filiere(stockee: str, demandees: tuple[str, ...]) -> bool:
    """Vrai si le libellé simple, ou une partie d'une liste de sigles, est demandé.

    MP retient ``mp`` et ``mp-mpi``. MP ne retient pas ``mp-info``.
    Même découpage que ``decouper_liste`` et ``LIBELLES``.
    """
    if not demandees:
        return True
    liste = decouper_liste(stockee)
    presentes = [LIBELLES[sigle] for sigle in liste] if liste else [libelle_filiere(stockee)]
    voulus = {libelle_filiere(demande) for demande in demandees}
    return any(presente in voulus for presente in presentes)


def est_simple(segment: str) -> bool:
    """Vrai pour un sigle du catalogue, pas pour une liste."""
    return (segment or "").strip().lower() in LIBELLES


def filiere_canonique(segment: str) -> str:
    """Première filière simple d'une liste, sinon le segment tel quel, en minuscules."""
    liste = decouper_liste(segment)
    if liste:
        return liste[0]
    return (segment or "").strip().lower()


def slugs_par_filiere(ep: dict) -> list[str]:
    """Slugs des fiches par filière d'une épreuve commune (vide si filière simple)."""
    from bellecopie.corpus.index import _slugify
    from bellecopie.corpus.index import slug as canonical_slug

    liste = decouper_liste(_slugify(str(ep.get("filiere") or "")))
    if not liste:
        return []
    return [
        canonical_slug(ep["concours"], LIBELLES[f], ep["matiere"], int(ep["annee"])) for f in liste
    ]
