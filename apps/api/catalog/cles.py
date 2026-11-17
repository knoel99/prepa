"""Clés hiérarchiques des documents, et correspondance depuis les noms actuels.

Les quatre premiers segments sont les filtres du catalogue. Une copie nommée
reste sous son nom de variante. Le nom ``copie`` n'est utilisé que pour l'ancienne
clé plate ``copies/<slug>.<ext>`` lorsqu'elle est la seule copie de l'épreuve.

Cette fonction ne lit pas le disque, n'écrit rien et n'envoie rien.
"""

from __future__ import annotations

import re

from bellecopie.corpus.index import _slugify
from catalog.filieres import filiere_canonique

_ANNEE = re.compile(r"^\d{4}$")
_EXT_MD = {"md", "markdown"}


def segments_epreuve(
    concours: str, filiere: str, matiere: str, annee: int | str
) -> tuple[str, str, str, str]:
    """Segments d'URL : mêmes règles que le slug, séparés.

    Une liste de filières est rangée sous sa première filière simple.
    Le slug d'une épreuve déjà simple ne change pas : ``MP`` reste ``mp``.
    """
    return (
        _slugify(concours),
        filiere_canonique(_slugify(filiere)),
        _slugify(matiere),
        _slugify(str(annee)),
    )


def decouper_slug(slug: str) -> tuple[str, str, str, str] | None:
    """``concours, filière, matière, année`` d'un slug, sans réécrire la filière."""
    decoupe = _decouper(slug)
    if decoupe is None or decoupe[1] != "":
        return None
    return decoupe[0]


def cle_annale(segments: tuple[str, str, str, str], role: str, ext: str) -> str:
    concours, filiere, matiere, annee = segments
    return f"annales/{concours}/{filiere}/{matiere}/{annee}/{role}.{ext}"


# ``annales/<slug>/sujet.pdf`` : un seul segment, le slug à tirets bas.
_CLE_ANNALE_PLATE = re.compile(
    r"annales/([^/]+)/(sujet|rapport)\.(pdf|md|markdown)\Z",
    re.IGNORECASE,
)
# ``annales/<concours>/<filière>/<matière>/<année>/sujet.pdf``.
_CLE_PDF_HIERARCHIQUE = re.compile(
    r"annales/[^/]+/[^/]+/[^/]+/\d{4}/(?:sujet|rapport)\.pdf\Z",
    re.IGNORECASE,
)


def reecrire_cle_plate(cle: str) -> str | None:
    """Ancienne clé ``annales/<slug>/sujet.pdf`` vers la clé à barres obliques.

    ``None`` si la clé n'est pas de cette forme, ou si le slug ne se découpe pas.
    Une liste de filières est rangée sous sa première filière simple.
    """
    if not isinstance(cle, str):
        return None
    match = _CLE_ANNALE_PLATE.fullmatch(cle.strip())
    if match is None:
        return None
    segments = decouper_slug(match.group(1))
    if segments is None:
        return None
    concours, filiere, matiere, annee = segments
    canon = (
        _slugify(concours),
        filiere_canonique(_slugify(filiere)),
        _slugify(matiere),
        _slugify(annee),
    )
    if not all(canon):
        return None
    return cle_annale(canon, match.group(2).lower(), match.group(3).lower())


def cle_plate_pdf(cle: str) -> str | None:
    """Ancienne adresse équivalente d'un PDF d'annale hiérarchique.

    Le retour vers la clé hiérarchique doit préserver exactement l'identité :
    des tirets bas dans les segments pourraient sinon rendre le slug ambigu.
    """
    if not isinstance(cle, str) or _CLE_PDF_HIERARCHIQUE.fullmatch(cle) is None:
        return None
    _, concours, filiere, matiere, annee, fichier = cle.split("/")
    plate = f"annales/{concours}_{filiere}_{matiere}_{annee}/{fichier}"
    return plate if reecrire_cle_plate(plate) == cle else None


def cle_pdf_fiche(
    concours: str,
    filiere: str,
    matiere: str,
    annee: int | str,
    cles_annales: list | None,
    role: str,
) -> str:
    """Clé publique du PDF. Toujours ``annales/<c>/<f>/<m>/<année>/<rôle>.pdf``.

    Une clé déjà hiérarchique stockée sur la fiche prime : le fichier partagé
    vit sous la première filière, pas sous chaque sigle. Une clé plate
    ``annales/<slug>/…`` est réécrite. Sinon la clé se déduit de l'identité.
    """
    suffixe = f"/{role}.pdf"
    stockees = [
        brute.strip()
        for brute in (cles_annales or [])
        if isinstance(brute, str) and brute.strip().lower().endswith(suffixe)
    ]
    for cle in stockees:
        if _CLE_PDF_HIERARCHIQUE.fullmatch(cle):
            return cle
    for cle in stockees:
        reecrite = reecrire_cle_plate(cle)
        if reecrite and reecrite.lower().endswith(suffixe):
            return reecrite
    return cle_annale(segments_epreuve(concours, filiere, matiere, annee), role, "pdf")


def assembler(cles: list | None) -> list[dict[str, str | None]]:
    """Regroupe les clés stockées par variante. Un PDF ne crée pas de clé Markdown."""
    if not cles:
        return []
    par: dict[str, dict[str, str | None]] = {}
    for brut in cles:
        if not isinstance(brut, str):
            continue
        cle = brut.strip()
        nom = cle.rsplit("/", 1)[-1]
        if "." not in nom:
            continue
        variante, ext = nom.rsplit(".", 1)
        ext = ext.lower()
        if not variante or "/" in variante or ext not in {"md", "markdown", "pdf"}:
            continue
        entree = par.setdefault(
            variante,
            {"variante": variante, "cle_md": None, "cle_pdf": None},
        )
        if ext in _EXT_MD and entree["cle_md"] is None:
            entree["cle_md"] = cle
        elif ext == "pdf" and entree["cle_pdf"] is None:
            entree["cle_pdf"] = cle
    return [par[nom] for nom in sorted(par)]


def _decouper(corps: str) -> tuple[tuple[str, str, str, str], str] | None:
    """``concours_filiere_matiere_annee`` puis, éventuellement, la variante."""
    morceaux = [morceau for morceau in corps.split("_") if morceau]
    index = next(
        (i for i, morceau in enumerate(morceaux) if _ANNEE.fullmatch(morceau) and i >= 3),
        None,
    )
    if index is None:
        return None
    concours = "_".join(morceaux[: index - 2])
    filiere = morceaux[index - 2]
    matiere = morceaux[index - 1]
    annee = morceaux[index]
    if not concours or not filiere or not matiere:
        return None
    reste = "_".join(morceaux[index + 1 :])
    return (concours, filiere, matiere, annee), reste
