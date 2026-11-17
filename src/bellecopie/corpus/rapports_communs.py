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
INSP 2025 et 2026 : plages de pages à la main, comme ATS (`INSP_2025`, `INSP_2026`).
Agrégation de mathématiques 2025 : rapport commun aux deux épreuves écrites (160 p.) ;
plages relevées à la main le 2026-11-17 (agent decoupeur-rapport) : §3.2 p. 16–48,
§3.3 p. 49–78 (le titre §3.3 commence en bas de p. 48) — `AGREG_MATHS_2025`. Le rapport 2026
n'est pas publié. Les oraux (leçons p. 79–112, modélisation p. 113–123) et la bibliothèque
(p. 124–160) ne sont pas des épreuves du registre.
"""

from __future__ import annotations

import warnings
from dataclasses import dataclass
from pathlib import Path

#: Une section ne commence « en haut de page » que si son titre est dans ce haut de page :
#: sinon la page de début de la section suivante contient encore la fin de celle-ci.
#: Le texte courant démarre vers y = 52 pt (page de 842 pt) et un vrai titre en haut de page
#: se situe à 65–83 pt : le seuil (84 pt) laisse passer ces titres, pas un titre à 112 pt.
_HAUT_DE_PAGE = 0.10

#: Écart (pages) toléré entre la page d'un signet et celle où son titre figure vraiment.
_DERIVE_SIGNET = 2

#: Marge (pt) laissée au-dessus du titre d'une épreuve lors du rognage d'une page partagée.
_MARGE_ROGNAGE = 4.0


@dataclass(frozen=True)
class Signet:
    niveau: int
    titre: str
    page: int  # 1-indexée, comme `fitz.Document.get_toc()`
    y: float | None = None  # ordonnée (pt, origine en haut) du titre sur sa page, si trouvé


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

# INSP : rapport du président des jurys commun (163 p. en 2026, 143 p. en 2025, au-delà des
# 100 pages de l'API PDF), sans signets : plages relevées à la main le 2026-11-17.
_INSP = (
    "question-contemporaine",
    "economie",
    "droit-public",
    "questions-a-reponses-courtes",
    "cas-pratique",
)


def _insp(
    annee: int, plages: tuple[tuple[int, int], ...]
) -> dict[str, tuple[tuple[int, int], ...]]:
    return {
        f"insp_externe_{matiere}_{annee}": (plage,)
        for matiere, plage in zip(_INSP, plages, strict=True)
    }


INSP_2026 = _insp(2026, ((15, 26), (27, 38), (39, 48), (49, 73), (74, 87)))
INSP_2025 = _insp(2025, ((11, 19), (20, 29), (30, 38), (39, 61), (62, 73)))

# Agrégation externe de mathématiques 2025 : un rapport commun (160 p.) pour les deux
# épreuves écrites ; plages relevées à la main le 2026-11-17 (agent decoupeur-rapport).
# §3.2 « mathématiques générales » p. 16–48 ; §3.3 « analyse et probabilités » p. 49–78
# (son titre commence en bas de p. 48, le contenu propre à §3.2 s'y termine).
AGREG_MATHS_2025: dict[str, tuple[tuple[int, int], ...]] = {
    "agregation_maths_mathematiques-generales_2025": ((16, 48),),
    "agregation_maths_analyse-et-probabilites_2025": ((49, 78),),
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
    """Signets corrigés (page réelle du titre, ordonnée) et « titre en haut de page ».

    Un signet peut pointer la page voisine de son titre : on cherche alors le titre sur les
    pages à ±1, ±2 ; introuvable, on garde la page du signet et on avertit.
    """
    bruts = [Signet(n, t.strip(), p) for n, t, p in doc.get_toc()]
    signets: list[Signet] = []
    en_haut: dict[int, bool] = {}
    for j, s in enumerate(bruts):
        trouve = None
        if s.titre:
            for d in (0, 1, -1, 2, -2)[: 1 + 2 * _DERIVE_SIGNET]:
                numero = s.page + d
                if not 1 <= numero <= doc.page_count:
                    continue
                zones = doc[numero - 1].search_for(s.titre[:60])
                if zones:
                    trouve = (numero, min(z.y0 for z in zones))
                    break
        if trouve is None:
            warnings.warn(
                f"signet {s.titre!r} (p.{s.page}) : titre introuvable sur les pages "
                f"{s.page - _DERIVE_SIGNET} à {s.page + _DERIVE_SIGNET}",
                stacklevel=2,
            )
            signets.append(s)
            en_haut[j] = False
            continue
        numero, y = trouve
        signets.append(Signet(s.niveau, s.titre, numero, y))
        hauteur = doc[numero - 1].rect.height
        en_haut[j] = y < hauteur * _HAUT_DE_PAGE
    return signets, en_haut


#: Rognage d'une page : (y0, y1) en pt, origine en haut ; ``None`` = pas de rognage de ce côté.
Rognage = tuple[float | None, float | None]


def _est_commun(chemin: str) -> bool:
    """Pages communes (remarques générales de la discipline, annexes) : jamais rognées."""
    return "Remarques générales" in chemin or chemin.startswith("Annexes")


def rognages_extrait(
    signets: list[Signet], chemins: tuple[str, ...], nb_pages: int, suite_en_haut
) -> dict[int, Rognage]:
    """Rognage vertical de la première et de la dernière page de la section de l'épreuve.

    La section ne garde que ce qui va de son titre à celui de la section suivante quand l'un
    ou l'autre n'est pas en haut de page. Une page qui appartient aussi à une partie commune
    de l'extrait n'est pas rognée.
    """
    rognees: dict[int, list[float | None]] = {}
    entieres: set[int] = set()
    for chemin in chemins:
        i = trouver(signets, chemin)
        debut, fin = plage_section(signets, i, nb_pages, suite_en_haut)
        if _est_commun(chemin):
            entieres.update(range(debut, fin + 1))
            continue
        s = signets[i]
        if s.y is not None and not suite_en_haut.get(i, True):
            rognees.setdefault(debut, [None, None])[0] = max(0.0, s.y - _MARGE_ROGNAGE)
        for j in range(i + 1, len(signets)):
            if signets[j].niveau <= s.niveau:
                suivant = signets[j]
                if suivant.y is not None and not suite_en_haut.get(j, True) and suivant.page == fin:
                    rognees.setdefault(fin, [None, None])[1] = max(0.0, suivant.y - _MARGE_ROGNAGE)
                break
    return {p: (haut, bas) for p, (haut, bas) in rognees.items() if p not in entieres}


def extraire(
    source: Path,
    pages: list[int],
    destination: Path,
    rognages: dict[int, Rognage] | None = None,
) -> None:
    """Écrit les ``pages`` (1-indexées) de ``source`` dans ``destination``.

    ``rognages`` : page de ``source`` → (y0, y1) à conserver (cropbox ; ``None`` = bord).
    """
    import fitz  # extra `ocr` (PyMuPDF)

    rognages = rognages or {}
    with fitz.open(source) as doc, fitz.open() as sortie:
        for page in pages:
            sortie.insert_pdf(doc, from_page=page - 1, to_page=page - 1)
            if page in rognages:
                haut, bas = rognages[page]
                r = sortie[-1].rect
                sortie[-1].set_cropbox(
                    fitz.Rect(
                        r.x0,
                        haut if haut is not None else r.y0,
                        r.x1,
                        bas if bas is not None else r.y1,
                    )
                )
        destination.parent.mkdir(parents=True, exist_ok=True)
        sortie.save(destination, garbage=3, deflate=True)


def plan(
    source_mines: Path | None,
    source_ats: Path | None,
    source_insp_2026: Path | None = None,
    source_insp_2025: Path | None = None,
    source_agreg_maths_2025: Path | None = None,
) -> dict[str, list[int]]:
    """Slug → pages de l'extrait, pour les documents fournis."""
    import fitz

    out: dict[str, list[int]] = {}
    if source_mines is not None:
        with fitz.open(source_mines) as doc:
            signets, en_haut = _signets_et_positions(doc)
            for sg, chemins in MINES_PONTS_2026.items():
                out[sg] = pages_extrait(signets, chemins, doc.page_count, en_haut)
    for source, table in (
        (source_ats, ATS_2026),
        (source_insp_2026, INSP_2026),
        (source_insp_2025, INSP_2025),
        (source_agreg_maths_2025, AGREG_MATHS_2025),
    ):
        if source is None:
            continue
        for sg, plages in table.items():
            pages = {1}
            for debut, fin in plages:
                pages.update(range(debut, fin + 1))
            out[sg] = sorted(pages)
    return out
