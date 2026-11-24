"""Projection du corpus local vers les clés du store documents (R2 ou disque).

Le moteur range les annales X sous des noms historiques
(``data/sources/annales/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf``).
Le store, lui, sert des clés stables (``annales/<slug>/sujet.pdf``). Cette
projection fait la correspondance à l'envoi : les fichiers locaux ne sont
pas renommés, et aucun blob n'entre en base.

L'identité (concours, filière, matière) reprend la page de garde utilisée
par ``scripts/generer_corriges_2026.sh``. Le slug est celui de
``bellecopie.corpus.index.slug``, le même que ``ExamContext.slug``.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from bellecopie import config
from bellecopie.corpus.index import ANNEE_MIN, chemins_epreuve, slug
from catalog.corriges import cle_figure, nom_valide, slug_source
from catalog.document_store import CleInvalide, FichierLocal, normaliser_cle
from catalog.filieres import slugs_par_filiere

# (concours, filière, matière) — ordre du calendrier des écrits, page de garde.
IDENTITES_ANNALES: tuple[tuple[str, str, str], ...] = (
    ("X-ENS", "MP", "Maths A"),
    ("X", "MP", "Maths B"),
    ("X-ENS", "MP", "Physique"),
    ("X", "MP", "Physique et SI"),
    ("X-ENS", "MP", "Informatique A"),
    ("X-ENS", "MP-PC-PSI", "Informatique B"),
    ("X-ENS", "MPI", "Physique MPI"),
    ("X-ENS", "MPI", "Informatique C"),
    ("X-ENS", "PC", "Maths PC"),
    ("X", "PC", "Physique A"),
    ("X-ENS", "PC", "Physique B"),
    ("X-ENS", "PC", "Chimie A"),
)

_ROLES = ("sujet", "rapport")
_NOMS_CANONIQUES = tuple(f"{role}.{ext}" for role in _ROLES for ext in ("pdf", "md", "markdown"))
_README = {"readme.md", "readme.markdown"}


def plan_canonique(
    *,
    annales_dir: Path | None,
    copies_dir: Path | None,
    programmes_dir: Path | None,
    corriges_dir: Path | None = None,
    sujets_latex_dir: Path | None = None,
    annee_min: int | None = None,
    annee_max: int | None = None,
) -> tuple[list[FichierLocal], list[str]]:
    """Fichiers à publier (clé stable) et notes sur ce qui a été écarté.

    Un dossier ``None`` ou absent est ignoré. Les liens symboliques ne
    partent pas. Une clé déjà retenue n'est pas écrasée : le premier
    fichier gagne (annales du moteur, puis fichiers déjà nommés
    ``sujet.pdf`` / ``rapport.pdf``, puis copies, puis corrigés, puis
    programmes).
    """
    cible: dict[str, FichierLocal] = {}
    ignores: list[str] = []
    bas = ANNEE_MIN if annee_min is None else annee_min
    haut = config.ANNEE_MAX if annee_max is None else annee_max

    if annales_dir is not None and annales_dir.is_dir():
        _annales_moteur(annales_dir, bas, haut, cible, ignores)
        _annales_deja_canoniques(annales_dir, cible, ignores)
    if copies_dir is not None and copies_dir.is_dir():
        _copies(copies_dir, cible, ignores)
    if corriges_dir is not None and corriges_dir.is_dir():
        _corriges(corriges_dir, cible, ignores)
    if programmes_dir is not None and programmes_dir.is_dir():
        _programmes(programmes_dir, cible, ignores)
    if sujets_latex_dir is not None and sujets_latex_dir.is_dir():
        _sujets_latex(sujets_latex_dir, cible, ignores)

    return [cible[cle] for cle in sorted(cible)], ignores


def _ajouter(cible: dict[str, FichierLocal], ignores: list[str], chemin: Path, cle: str) -> None:
    if chemin.is_symlink() or not chemin.is_file():
        return
    try:
        cle_ok = normaliser_cle(cle)
    except CleInvalide as exc:
        ignores.append(f"{chemin} : {exc}")
        return
    deja = cible.get(cle_ok)
    if deja is not None:
        if deja.chemin != chemin:
            ignores.append(f"{chemin} : clé {cle_ok} déjà retenue ({deja.chemin})")
        return
    cible[cle_ok] = FichierLocal(cle_ok, chemin)


def _annales_moteur(
    annales_dir: Path,
    annee_min: int,
    annee_max: int,
    cible: dict[str, FichierLocal],
    ignores: list[str],
) -> None:
    for concours, filiere, matiere in IDENTITES_ANNALES:
        for annee in range(annee_min, annee_max + 1):
            chemins = chemins_epreuve(matiere, annee)
            sg = slug(concours, filiere, matiere, annee)
            for role, pdf_config in (("sujet", chemins.sujet), ("rapport", chemins.rapport)):
                try:
                    relatif = pdf_config.relative_to(config.ANNALES_DIR)
                except ValueError:
                    ignores.append(f"{pdf_config} : hors de {config.ANNALES_DIR}")
                    continue
                pdf = annales_dir / relatif
                _ajouter(cible, ignores, pdf, f"annales/{sg}/{role}.pdf")
                _ajouter(cible, ignores, pdf.with_suffix(".md"), f"annales/{sg}/{role}.md")


def _annales_deja_canoniques(
    annales_dir: Path, cible: dict[str, FichierLocal], ignores: list[str]
) -> None:
    """Fichiers déjà posés comme ``annales/<slug>/sujet.pdf`` (banques externes)."""
    for enfant in sorted(annales_dir.iterdir(), key=lambda p: p.name):
        if not enfant.is_dir() or enfant.is_symlink() or enfant.name.startswith((".", "_")):
            continue
        for nom in _NOMS_CANONIQUES:
            _ajouter(cible, ignores, enfant / nom, f"annales/{enfant.name}/{nom}")


def _copies(copies_dir: Path, cible: dict[str, FichierLocal], ignores: list[str]) -> None:
    """Une clé ``copies/<slug>.md`` (et le PDF jumeau) par épreuve.

    S'il y a plusieurs fournisseurs, on publie le corrigé (rapport de jury)
    de préférence à une copie IA, puis le fournisseur ``opus``, puis l'ordre
    lexicographique. Les autres restent en base via ``ingest_catalog``.
    Un ``.tex`` n'est pas une extension servie : seul son ``.pdf`` jumeau part.
    """
    from bellecopie.generation.meta import PREFIXES, lire_meta

    metas: list[Path] = []
    vus: set[str] = set()
    for prefixe in PREFIXES:
        for meta_path in sorted(copies_dir.glob(f"{prefixe}*.meta.json")):
            if meta_path.name in vus or meta_path.is_symlink() or not meta_path.is_file():
                continue
            vus.add(meta_path.name)
            metas.append(meta_path)

    # slug → (rang, markdown|None, pdf|None, libellé du run retenu)
    gagnants: dict[str, tuple[tuple, Path | None, Path | None, str]] = {}
    for meta_path in metas:
        lu = _lire_candidat(copies_dir, meta_path, lire_meta, ignores)
        if lu is None:
            continue
        sg, rang, md, pdf, label = lu
        actuel = gagnants.get(sg)
        if actuel is None or rang < actuel[0]:
            if actuel is not None:
                ignores.append(f"{actuel[3]} : non retenu pour copies/{sg}.* ({label} prioritaire)")
            gagnants[sg] = (rang, md, pdf, label)
        else:
            ignores.append(f"{label} : non retenu pour copies/{sg}.* ({actuel[3]} prioritaire)")

    for sg, (_rang, md, pdf, _label) in sorted(gagnants.items()):
        if md is not None:
            ext = "markdown" if md.suffix.lower() == ".markdown" else "md"
            _ajouter(cible, ignores, md, f"copies/{sg}.{ext}")
        if pdf is not None:
            _ajouter(cible, ignores, pdf, f"copies/{sg}.pdf")


def _lire_candidat(copies_dir, meta_path, lire_meta, ignores):
    try:
        meta = lire_meta(meta_path)
        ep = meta["epreuve"]
        sorties = meta["sorties"]
        modele = meta.get("modele") or {}
        sg = slug(ep["concours"], ep["filiere"], ep["matiere"], int(ep["annee"]))
        copie_nom = sorties.get("copie")
        if not copie_nom:
            raise KeyError("sorties.copie")
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        ignores.append(f"{meta_path.name} : méta illisible ({exc})")
        return None

    copie_path = copies_dir / copie_nom
    if copie_path.is_symlink() or not copie_path.is_file():
        ignores.append(f"{meta_path.name} : fichier copie introuvable ({copie_nom})")
        return None

    suffixe = copie_path.suffix.lower()
    md = copie_path if suffixe in {".md", ".markdown"} else None
    if suffixe == ".pdf":
        pdf = copie_path
    else:
        jumeau = copie_path.with_suffix(".pdf")
        pdf = jumeau if jumeau.is_file() and not jumeau.is_symlink() else None
    if md is None and pdf is None:
        ignores.append(f"{copie_nom} : ni Markdown ni PDF publiable")
        return None

    provider = str(modele.get("provider") or "")
    rang = (
        0 if meta.get("est_corrige") else 1,
        0 if provider == "opus" else 1,
        provider,
        copie_path.name,
    )
    nature = "corrigé" if meta.get("est_corrige") else "copie IA"
    label = f"{provider or '?'} {nature} ({copie_path.name})"
    return sg, rang, md, pdf, label


# Contrat docs/CORRIGES.md : clé de `sorties` → nom de l'objet sous corriges/<slug>/.
_CORRIGES = (("corrige_brut", "brut.md"), ("corrige_guide", "guide.md"))
# Exports compilés à côté du Markdown (scripts/exporter de corriges-concours), facultatifs.
_EXPORTS = (".pdf", ".tex")


def _corriges(corriges_dir: Path, cible: dict[str, FichierLocal], ignores: list[str]) -> None:
    """``corriges/<slug>/brut.md`` et ``corriges/<slug>/guide.md`` par méta du contrat.

    Le slug est recalculé depuis ``epreuve`` (comme ``ingest_catalog``), pas lu
    dans le champ ``slug`` ni dans le nom du fichier. Si un dossier de filière simple
    devient commun, sa clé Markdown historique est également actualisée. La revue reste locale et
    en base (``analyse``) : elle ne part pas sur R2. Les figures
    (``figures/<slug source>/*.svg``) partent sous ``corriges/<slug source>/figures/``.

    Les exports PDF et LaTeX (``corrige-brut_<slug>.pdf`` / ``.tex`` à côté du
    Markdown) partent sous ``corriges/<slug>/brut.pdf`` / ``brut.tex`` quand ils
    existent. Pour une épreuve commune, ils partent aussi sous le slug de chaque
    fiche par filière (``slugs_par_filiere``, comme le Markdown rattaché par
    ``ingest_catalog --fiches-par-filiere``) : la présence se lit alors par clé
    exacte, sans table de correspondance.
    """
    for meta_path in sorted(corriges_dir.glob("corrige_*.meta.json")):
        if meta_path.is_symlink() or not meta_path.is_file():
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            ep = meta["epreuve"]
            sorties = meta["sorties"]
            sg = slug(ep["concours"], ep["filiere"], ep["matiere"], int(ep["annee"]))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            ignores.append(f"{meta_path.name} : méta illisible ({exc})")
            continue
        source = slug_source(meta, sg)
        fiches = slugs_par_filiere(ep)
        # Une fiche auparavant publiée seule peut garder sa clé Markdown en base.
        # Son propre dossier public alimente désormais aussi les autres filières.
        textes = (sg, source) if source in fiches else (sg,)
        if meta.get("historique"):
            for cible_slug in {sg, *fiches}:
                _ajouter(cible, ignores, meta_path, f"corriges/{cible_slug}/meta.json")
        for cle, nom in _CORRIGES:
            fichier = sorties.get(cle)
            chemin = corriges_dir / fichier if fichier else None
            if chemin is None or chemin.is_symlink() or not chemin.is_file():
                ignores.append(f"{meta_path.name} : {cle} introuvable ({fichier})")
                continue
            for cible_slug in textes:
                _ajouter(cible, ignores, chemin, f"corriges/{cible_slug}/{nom}")
            _exports(chemin, [sg, *fiches], nom, cible, ignores)
        _figures(corriges_dir, source, cible, ignores)


def _exports(
    markdown: Path,
    slugs: list[str],
    nom: str,
    cible: dict[str, FichierLocal],
    ignores: list[str],
) -> None:
    """``corrige-<nature>_<slug>.{pdf,tex}`` → ``corriges/<slug>/<nature>.{pdf,tex}``."""
    nature = Path(nom).stem
    for ext in _EXPORTS:
        chemin = markdown.with_suffix(ext)
        if chemin.is_symlink() or not chemin.is_file():
            continue
        for sg in dict.fromkeys(slugs):
            _ajouter(cible, ignores, chemin, f"corriges/{sg}/{nature}{ext}")


def _figures(
    corriges_dir: Path, sg: str, cible: dict[str, FichierLocal], ignores: list[str]
) -> None:
    """``figures/<slug>/<nom>.svg`` → ``corriges/<slug>/figures/<nom>.svg``.

    Seuls les SVG au premier niveau partent : ``src/`` (sources du dessin) et tout
    nom hors kebab-case ASCII restent locaux.
    """
    dossier = corriges_dir / "figures" / sg
    if dossier.is_symlink() or not dossier.is_dir():
        return
    for chemin in sorted(dossier.iterdir()):
        if chemin.is_dir() or chemin.suffix.lower() != ".svg":
            continue
        if not nom_valide(chemin.stem) or chemin.suffix != ".svg":
            ignores.append(f"{chemin} : nom de figure hors contrat (kebab-case ASCII .svg)")
            continue
        _ajouter(cible, ignores, chemin, cle_figure(sg, chemin.stem))


def _programmes(programmes_dir: Path, cible: dict[str, FichierLocal], ignores: list[str]) -> None:
    for dossier, sous_dossiers, noms in os.walk(programmes_dir, followlinks=False):
        sous_dossiers[:] = sorted(
            nom for nom in sous_dossiers if not nom.startswith((".", "_")) and nom != "__pycache__"
        )
        for nom in sorted(noms):
            if nom.startswith(".") or nom.lower() in _README:
                continue
            chemin = Path(dossier) / nom
            if chemin.is_symlink() or not chemin.is_file():
                continue
            if chemin.suffix.lower() not in {".pdf", ".md", ".markdown"}:
                continue
            relatif = chemin.relative_to(programmes_dir).as_posix()
            _ajouter(cible, ignores, chemin, f"programmes/{relatif}")


# Sujets transcrits en LaTeX : `<dossier>/<slug>/sujet.{tex,pdf}` (branche de données).
_SUJETS_LATEX = (("sujet.tex", "sujet.tex"), ("sujet.pdf", "sujet-latex.pdf"))
_SLUG_EPREUVE = re.compile(r"[a-z0-9][a-z0-9.-]*_[a-z0-9][a-z0-9.-]*_[a-z0-9][a-z0-9.-]*_\d{4}\Z")


def _sujets_latex(dossier: Path, cible: dict[str, FichierLocal], ignores: list[str]) -> None:
    """``<slug>/sujet.tex`` → ``annales/<slug>/sujet.tex`` ; ``sujet.pdf`` → ``sujet-latex.pdf``.

    Le PDF recompilé ne remplace jamais ``sujet.pdf`` (le sujet officiel reste
    le document affiché). Pour une épreuve commune (``ccinp_mp-mpi-…``), les deux
    fichiers partent aussi sous le slug de chaque fiche par filière, comme les
    exports des corrigés : la présence se lit par clé exacte. Les figures et le
    préambule restent hors R2.
    """
    for sous in sorted(dossier.iterdir()):
        if sous.is_symlink() or not sous.is_dir():
            continue
        sg = sous.name
        if not _SLUG_EPREUVE.match(sg):
            ignores.append(f"{sous} : dossier hors forme <concours>_<filiere>_<matiere>_<annee>")
            continue
        concours, filiere, matiere, annee = sg.split("_")
        ep = {"concours": concours, "filiere": filiere, "matiere": matiere, "annee": annee}
        try:
            slugs = [sg, *slugs_par_filiere(ep)]
        except KeyError:
            slugs = [sg]
        for source, nom in _SUJETS_LATEX:
            for cle_slug in dict.fromkeys(slugs):
                _ajouter(cible, ignores, sous / source, f"annales/{cle_slug}/{nom}")
