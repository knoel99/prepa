"""Rapports de jury communs à plusieurs épreuves : extraction de la part de chaque épreuve.

Certaines banques publient un seul rapport pour toutes leurs épreuves écrites (Mines-Ponts
2026 : 115 pages ; ATS 2026 : 52 pages, écrits et oraux). Le site héberge, comme pour les
années précédentes, un ``rapport.pdf`` **par épreuve**, et la génération au niveau ``jury``
ne doit injecter que la partie utile (le plafond de l'API PDF d'Anthropic est de 100 pages).

Chaque extrait garde la page de garde (provenance), les remarques générales de la discipline
quand le rapport en a, la section de l'épreuve et son annexe. Le lien « Ouvrir le rapport du
jury » de la fiche reste l'URL officielle du document complet.

Mines-Ponts : sections repérées par les signets du PDF. ATS : pas de signets, plages de pages
relevées à la main le 2026-11-10 (section 4 « Rapports des jurys », écrits seulement).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

#: Une section ne commence « en haut de page » que si son titre est dans ce haut de page :
#: sinon la page de début de la section suivante contient encore la fin de celle-ci.
_HAUT_DE_PAGE = 0.2


@dataclass(frozen=True)
class Signet:
    niveau: int
    titre: str
    page: int  # 1-indexée, comme `fitz.Document.get_toc()`


# Slug d'épreuve → titres de signets (dans l'ordre) qui forment son extrait.
_MATHS = "Mathématiques » Remarques générales et conseils"
_PHYS = "Physique » Remarques générales"
_CHIMIE = "Chimie » Remarques générales"
MINES_PONTS_2026: dict[str, tuple[str, ...]] = {
    "mines-ponts_mp_maths-1_2026": (
        _MATHS,
        "Mathématiques 1 - filières MP et MPI",
        "Annexes » Mathématiques 1 MP/MPI",
    ),
    "mines-ponts_mp_maths-2_2026": (
        _MATHS,
        "Mathématiques 2 - filière MP et MPI",
        "Annexes » Mathématiques 2 MP/MPI",
    ),
    "mines-ponts_mp_physique-1_2026": (
        _PHYS,
        "Physique 1 - filières MP et MPI",
        "Annexes » Physique 1 MP-MPI",
    ),
    "mines-ponts_mp_physique-2_2026": (_PHYS, "Physique 2 - filière MP", "Annexes » Physique 2 MP"),
    "mines-ponts_mp_chimie_2026": (_CHIMIE, "Chimie - filière MP", "Annexes » Chimie MP"),
    "mines-ponts_mp_informatique_2026": (
        "Informatique option MP",
        "Annexes » Informatique option MP",
    ),
    "mines-ponts_mp_sciences-industrielles_2026": ("Sciences Industrielles", "Annexes » SI MP"),
    "mines-ponts_mpi_maths-1_2026": (
        _MATHS,
        "Mathématiques 1 - filières MP et MPI",
        "Annexes » Mathématiques 1 MP/MPI",
    ),
    "mines-ponts_mpi_maths-2_2026": (
        _MATHS,
        "Mathématiques 2 - filière MP et MPI",
        "Annexes » Mathématiques 2 MP/MPI",
    ),
    "mines-ponts_mpi_physique-1_2026": (
        _PHYS,
        "Physique 1 - filières MP et MPI",
        "Annexes » Physique 1 MP-MPI",
    ),
    "mines-ponts_mpi_physique-2_2026": (
        _PHYS,
        "Physique 2 - filière MPI",
        "Annexes » Physique 2 MPI",
    ),
    "mines-ponts_mpi_informatique-1_2026": (
        "Informatique 1 filière MPI",
        "Annexes » Informatique 1 MPI",
    ),
    "mines-ponts_mpi_informatique-2_2026": (
        "Informatique 2 filière MPI",
        "Annexes » Informatique 2 MPI",
    ),
    "mines-ponts_pc_maths-1_2026": (
        _MATHS,
        "Mathématiques 1 - filière PC",
        "Annexes » Mathématiques 1 PC",
    ),
    "mines-ponts_pc_maths-2_2026": (
        _MATHS,
        "Mathématiques 2 - filière PC",
        "Annexes » Mathématiques 2 PC",
    ),
    "mines-ponts_pc_physique-1_2026": (_PHYS, "Physique 1 - filière PC", "Annexes » Physique 1 PC"),
    "mines-ponts_pc_physique-2_2026": (_PHYS, "Physique 2 - filière PC", "Annexes » Physique 2 PC"),
    "mines-ponts_pc_chimie_2026": (_CHIMIE, "Chimie - filière PC", "Annexes » Chimie PC"),
    "mines-ponts_psi_maths-1_2026": (
        _MATHS,
        "Mathématiques 1 - filière PSI",
        "Annexes » Mathématiques 1 PSI",
    ),
    "mines-ponts_psi_maths-2_2026": (
        _MATHS,
        "Mathématiques 2 - filière PSI",
        "Annexes » Mathématiques 2 PSI",
    ),
    "mines-ponts_psi_physique-1_2026": (
        _PHYS,
        "Physique 1 - filière PSI",
        "Annexes » Physique 1 PSI",
    ),
    "mines-ponts_psi_physique-2_2026": (
        _PHYS,
        "Physique 2 - filière PSI",
        "Annexes » Physique 2 PSI",
    ),
    "mines-ponts_psi_chimie_2026": (_CHIMIE, "Chimie - filière PSI", "Annexes » Chimie PSI"),
    "mines-ponts_psi_sciences-industrielles_2026": ("Sciences Industrielles", "Annexes » SI PSI"),
    "mines-ponts_mp-pc-psi_informatique-commune_2026": (
        "Informatique commune aux filières MP, PC et PSI",
        "Annexes » Informatique commune MP, PC et PSI",
    ),
    # Français : rapport indépendant (le rapport commun n'y renvoie que par un lien).
    "mines-ponts_mp-mpi-pc-psi_langue-vivante_2026": ("Langues Vivantes",),
}

# Slug → plages de pages (1-indexées, bornes incluses), page de garde ajoutée en tête.
ATS_2026: dict[str, tuple[tuple[int, int], ...]] = {
    "ats_ats_francais_2026": ((17, 23),),
    "ats_ats_anglais_2026": ((24, 24),),
    "ats_ats_physique_2026": ((28, 30),),
    "ats_ats_maths_2026": ((35, 35),),
    "ats_ats_sciences-industrielles_2026": ((41, 46),),
}


def trouver(signets: list[Signet], chemin: str) -> int:
    """Indice du signet ``Titre`` (première occurrence) ou ``Ancre » Titre`` (première
    occurrence après l'ancre : « Annexes » Français » n'est pas le « Français » du corps).
    """
    depart = 0
    titre = chemin
    if " » " in chemin:
        ancre, titre = chemin.split(" » ", 1)
        depart = trouver(signets, ancre) + 1
    for i in range(depart, len(signets)):
        if signets[i].titre == titre:
            return i
    raise ValueError(f"signet introuvable : {chemin!r}")


def plage_section(
    signets: list[Signet], i: int, nb_pages: int, suite_en_haut: dict[int, bool]
) -> tuple[int, int]:
    """Pages ``(début, fin)`` d'une section : jusqu'au prochain signet de niveau ≤ au sien.

    ``suite_en_haut[j]`` dit si le titre du signet ``j`` est en haut de sa page. Si oui, la
    section précédente s'arrête à la page d'avant ; sinon elle déborde sur cette page.
    """
    debut = signets[i].page
    for j in range(i + 1, len(signets)):
        if signets[j].niveau <= signets[i].niveau:
            suivante = signets[j].page
            fin = suivante - 1 if suite_en_haut.get(j, True) else suivante
            return debut, max(debut, fin)
    return debut, nb_pages


def pages_extrait(
    signets: list[Signet], chemins: tuple[str, ...], nb_pages: int, suite_en_haut
) -> list[int]:
    """Pages (1-indexées, triées, sans doublon) de l'extrait, page de garde comprise."""
    pages = {1}
    for chemin in chemins:
        debut, fin = plage_section(signets, trouver(signets, chemin), nb_pages, suite_en_haut)
        pages.update(range(debut, fin + 1))
    return sorted(pages)


def _signets_et_positions(doc) -> tuple[list[Signet], dict[int, bool]]:
    signets = [Signet(n, t.strip(), p) for n, t, p in doc.get_toc()]
    en_haut: dict[int, bool] = {}
    for j, s in enumerate(signets):
        page = doc[s.page - 1]
        zones = page.search_for(s.titre[:60]) if s.titre else []
        en_haut[j] = bool(zones) and min(z.y0 for z in zones) < page.rect.height * _HAUT_DE_PAGE
    return signets, en_haut


def extraire(source: Path, pages: list[int], destination: Path) -> None:
    """Écrit les ``pages`` (1-indexées) de ``source`` dans ``destination``."""
    import fitz  # extra `ocr` (PyMuPDF)

    with fitz.open(source) as doc, fitz.open() as sortie:
        for page in pages:
            sortie.insert_pdf(doc, from_page=page - 1, to_page=page - 1)
        destination.parent.mkdir(parents=True, exist_ok=True)
        sortie.save(destination, garbage=3, deflate=True)


def plan(source_mines: Path | None, source_ats: Path | None) -> dict[str, list[int]]:
    """Slug → pages de l'extrait, pour les documents fournis."""
    import fitz

    out: dict[str, list[int]] = {}
    if source_mines is not None:
        with fitz.open(source_mines) as doc:
            signets, en_haut = _signets_et_positions(doc)
            for sg, chemins in MINES_PONTS_2026.items():
                out[sg] = pages_extrait(signets, chemins, doc.page_count, en_haut)
    if source_ats is not None:
        for sg, plages in ATS_2026.items():
            pages = {1}
            for debut, fin in plages:
                pages.update(range(debut, fin + 1))
            out[sg] = sorted(pages)
    return out
