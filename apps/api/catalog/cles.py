"""Clés hiérarchiques des documents, et correspondance depuis les noms actuels.

Les quatre premiers segments sont les filtres du catalogue. Une copie nommée
reste sous son nom de variante. Le nom ``copie`` n'est utilisé que pour l'ancienne
clé plate ``copies/<slug>.<ext>`` lorsqu'elle est la seule copie de l'épreuve.

Cette fonction ne lit pas le disque, n'écrit rien et n'envoie rien.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from bellecopie.corpus.index import _slugify
from catalog.filieres import decouper_liste, filiere_canonique

_ANNEE = re.compile(r"^\d{4}$")
_EXT = ("md", "markdown", "pdf")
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


def cle_copie(segments: tuple[str, str, str, str], variante: str, ext: str) -> str:
    concours, filiere, matiere, annee = segments
    return f"copies/{concours}/{filiere}/{matiere}/{annee}/{variante}.{ext}"


@dataclass(frozen=True)
class LigneCorrespondance:
    """Un fichier trouvé, et la clé qu'il prendrait. ``cle`` vide : il n'est pas repris."""

    ancien: str
    cle: str | None
    motif: str


@dataclass(frozen=True)
class _Brouillon:
    ancien: str
    sorte: str  # variante | plat | annale
    segments: tuple[str, str, str, str]
    variante: str
    ext: str
    role: str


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


def correspondre(chemins: list[str]) -> list[LigneCorrespondance]:
    """Ancien chemin vers nouvelle clé. L'ordre d'entrée est conservé."""
    brouillons = [parse for chemin in chemins if (parse := _parser(chemin)) is not None]
    avec_variante = {
        brouillon.segments for brouillon in brouillons if brouillon.sorte == "variante"
    }
    lignes: list[LigneCorrespondance] = []
    for brouillon in brouillons:
        if brouillon.sorte == "annale":
            cle = cle_annale(brouillon.segments, brouillon.role, brouillon.ext)
            lignes.append(LigneCorrespondance(brouillon.ancien, cle, "annale"))
        elif brouillon.sorte == "variante":
            cle = cle_copie(brouillon.segments, brouillon.variante, brouillon.ext)
            lignes.append(LigneCorrespondance(brouillon.ancien, cle, "variante"))
        elif brouillon.segments in avec_variante:
            lignes.append(
                LigneCorrespondance(
                    brouillon.ancien,
                    None,
                    "non repris : plusieurs variantes",
                )
            )
        else:
            cle = cle_copie(brouillon.segments, "copie", brouillon.ext)
            lignes.append(LigneCorrespondance(brouillon.ancien, cle, "copie unique"))
    return lignes


def _parser(chemin: str) -> _Brouillon | None:
    posix = chemin.replace("\\", "/").strip()
    if not posix or posix.endswith("/"):
        return None
    base = posix.rsplit("/", 1)[-1]
    if base.startswith(".") or base.startswith("analyse_"):
        return None
    for prefixe in ("copie_", "corrige_"):
        if not base.startswith(prefixe):
            continue
        ext = _extension(base)
        if ext is None:
            return None
        corps = base[len(prefixe) : -len(ext) - 1]
        decoupe = _decouper(corps)
        if decoupe is None or not decoupe[1]:
            return None
        segments, reste = decoupe
        segments = _segments_canoniques(segments)
        variante = _normaliser_variante(reste)
        if not variante:
            return None
        return _Brouillon(posix, "variante", segments, variante, ext, "")
    plat = re.search(r"(?:^|/)copies/([^/]+)\.(md|markdown|pdf)$", posix, re.IGNORECASE)
    if plat:
        ext = plat.group(2).lower()
        decoupe = _decouper(plat.group(1))
        if decoupe is not None and decoupe[1] == "":
            return _Brouillon(posix, "plat", _segments_canoniques(decoupe[0]), "copie", ext, "")
    annale = re.search(
        r"(?:^|/)annales/([^/]+)/(sujet|rapport)\.(md|markdown|pdf)$",
        posix,
        re.IGNORECASE,
    )
    if annale:
        decoupe = _decouper(annale.group(1))
        if decoupe is not None and decoupe[1] == "":
            return _Brouillon(
                posix,
                "annale",
                _segments_canoniques(decoupe[0]),
                "",
                annale.group(3).lower(),
                annale.group(2).lower(),
            )
    return None


def _extension(nom: str) -> str | None:
    bas = nom.lower()
    for ext in _EXT:
        if bas.endswith(f".{ext}"):
            return ext
    return None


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


def _segments_canoniques(
    segments: tuple[str, str, str, str],
) -> tuple[str, str, str, str]:
    """La clé de fichier d'une liste tient sous la première filière simple."""
    concours, filiere, matiere, annee = segments
    if decouper_liste(filiere) is None:
        return segments
    return (concours, filiere_canonique(filiere), matiere, annee)


def _normaliser_variante(reste: str) -> str:
    """``opus_high`` devient ``opus-high``. Le suffixe ``_latex`` ne fait pas partie du nom."""
    if reste.endswith("_latex"):
        reste = reste[: -len("_latex")]
    reste = reste.strip("_-")
    return reste.replace("_", "-")
