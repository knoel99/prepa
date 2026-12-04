"""Index du corpus : résolution des chemins sujet / rapport / copie IA d'une épreuve.

Encode les conventions de nommage des annales X (éparpillées jusqu'ici dans le script
shell de génération) :
- Maths A/B : dossier `x-ens_mp_maths_<annee>/`, fichiers `<annee>_<pfx>_SUJET_MATHS_<A|B>_X.pdf` ;
- Physique  : dossier `x_mp_physique/`, fichiers `<annee>_MP_SUJET_PHYSIQUE_X.pdf` ;
- Info A     : dossier `x_mp_info/`, fichiers `<annee>_<pfx>_SUJET_INFO_A_X.pdf` ;
où `<pfx>` vaut `MP-MPI` à partir de 2023 (réforme MPI), sinon `MP` — sauf en physique,
restée `MP`.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from .. import config

# Spécification de nommage par matière (clé normalisée en minuscules).
# `prefixe` fixe le segment filière du nom de fichier (sinon MP / MP-MPI selon l'année) ;
# `suffixe` termine le nom (« _X » historique des épreuves MP, vide pour les codes déjà
# lettrés comme PHYSIQUE_A).
_EPREUVES: dict[str, dict] = {
    # Filières MP / MPI (corpus historique).
    "maths a": {"sousdossier": "x-ens_mp_maths_{annee}", "code": "MATHS_A", "mpmpi": True},
    "maths b": {"sousdossier": "x-ens_mp_maths_{annee}", "code": "MATHS_B", "mpmpi": True},
    "physique": {"sousdossier": "x_mp_physique", "code": "PHYSIQUE", "mpmpi": False},
    "informatique a": {"sousdossier": "x_mp_info", "code": "INFO_A", "mpmpi": True},
    "physique et si": {
        "sousdossier": "x_mp_phys-si",
        "code": "PHYS_SI",
        "mpmpi": False,
        "prefixe": "MP",
    },
    # Informatique B : épreuve commune aux filières MP, PC et PSI.
    "informatique b": {
        "sousdossier": "x_info-b",
        "code": "INFO_B",
        "mpmpi": False,
        "prefixe": "MP-PC-PSI",
    },
    "informatique c": {
        "sousdossier": "x_mpi_info",
        "code": "INFO_C",
        "mpmpi": False,
        "prefixe": "MPI",
    },
    "physique mpi": {
        "sousdossier": "x_mpi_physique",
        "code": "PHYSIQUE",
        "mpmpi": False,
        "prefixe": "MPI",
    },
    # Filière PC (nommage repris des dossiers 2025 déjà présents sur disque).
    "maths pc": {
        "sousdossier": "x-ens_pc_maths_{annee}",
        "code": "MATHS",
        "mpmpi": False,
        "prefixe": "PC",
    },
    "physique a": {
        "sousdossier": "x-ens_pc_physique_{annee}",
        "code": "PHYSIQUE_A",
        "mpmpi": False,
        "prefixe": "PC",
        "suffixe": "",
    },
    "physique b": {
        "sousdossier": "x-ens_pc_physique_{annee}",
        "code": "PHYSIQUE_B",
        "mpmpi": False,
        "prefixe": "PC",
        "suffixe": "",
    },
    "chimie a": {
        "sousdossier": "x-ens_pc_chimie_{annee}",
        "code": "CHIMIE_A",
        "mpmpi": False,
        "prefixe": "PC",
        "suffixe": "",
    },
}

# Les fichiers locaux et les copies publiées sous l'ancien nom contiennent en réalité
# les rapports ENS MPI1/MPI2 puis C/D. Les nouvelles sources utilisent un nom distinct.
ANNEES_RAPPORTS_MP_REATTRIBUES = range(2010, 2019)
RAPPORTS_MP_REATTRIBUES = frozenset(
    f"{identite}_{annee}"
    for identite in ("x-ens_mp_maths-a", "x_mp_maths-b", "x-ens_mp_maths-b")
    for annee in ANNEES_RAPPORTS_MP_REATTRIBUES
) | {
    "x_mp_premiere-composition-de-mathematiques_2010",
    "x_mp_deuxieme-composition-de-mathematiques_2010",
}

# Première année couverte par le corpus (pour énumérer les annales antérieures).
ANNEE_MIN = 2010


def _slugify(part: str) -> str:
    """Minuscules ASCII ; accents dépliés, autres caractères non sûrs -> tirets.

    Slug ASCII pur : le routeur Django (`<slug:...>`) ne matche pas les accents, donc
    « Culture générale » -> « culture-generale » (et non « …générale », qui donnerait 404).
    """
    part = unicodedata.normalize("NFKD", part).encode("ascii", "ignore").decode()
    return re.sub(r"[^\w.-]+", "-", part.lower()).strip("-")


def slug(concours: str, filiere: str, matiere: str, annee: int) -> str:
    """Slug canonique d'une épreuve (identique à celui des noms de corrigés générés)."""
    return "_".join(_slugify(p) for p in (concours, filiere, matiere, str(annee)))


def slugs_rattaches(epreuve) -> list[str]:
    """Source commune et publications par filière, sans créer plusieurs sujets."""
    sigles = {"mp", "mpi", "pc", "psi", "pt", "tsi", "tpc", "tb", "bcpst", "ats", "ecg", "ect"}
    identifiants = [slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee)]
    morceaux = epreuve.filiere.lower().split("-")
    if morceaux == ["m prime", "p prime"]:
        return [
            *identifiants,
            *(slug(epreuve.concours, f, epreuve.matiere, epreuve.annee) for f in morceaux),
        ]
    if len(morceaux) > 1 and all(morceau in sigles for morceau in morceaux):
        identifiants.extend(
            slug(epreuve.concours, f, epreuve.matiere, epreuve.annee) for f in morceaux
        )
    return identifiants


def _spec(matiere: str) -> dict:
    cle = matiere.strip().lower()
    if cle not in _EPREUVES:
        raise ValueError(
            f"matière inconnue pour l'index du corpus : {matiere!r} "
            f"(attendu : {', '.join(_EPREUVES)})"
        )
    return _EPREUVES[cle]


def _prefixe(annee: int, mpmpi: bool) -> str:
    return "MP-MPI" if (mpmpi and annee >= 2023) else "MP"


@dataclass(frozen=True)
class ExamPaths:
    annee: int
    sujet: Path
    rapport: Path

    def complet(self) -> bool:
        return self.sujet.exists() and self.rapport.exists()


def chemins_epreuve(
    matiere: str, annee: int, concours: str = "X-ENS", filiere: str = "MP"
) -> ExamPaths:
    """Chemins (sujet, rapport) d'une épreuve donnée — existants ou non.

    Hors X / X-ENS (Centrale, Mines-Ponts, CCINP, e3a, Banque PT, BCE…), la nomenclature
    X ne s'applique pas : les documents sont déposés par `corpus.banques` sous
    `annales/<slug>/{sujet,rapport}.pdf`, ou `sujet.txt` si le registre déclare une
    source HTML. L'import du registre reste différé : il importe `slug` d'ici.
    """
    # Les compositions communes aux quatre filières ont un seul dossier, même si on
    # prépare la copie d'une seule filière. Le registre porte le périmètre de la session.
    if concours.upper() in {"X", "X-ENS"} and matiere.strip().lower() not in _EPREUVES:
        from .banques import BANQUES_EXTERNES

        for ep in BANQUES_EXTERNES:
            if (
                ep.annee == annee
                and ep.concours == concours.upper()
                and _slugify(ep.matiere) == _slugify(matiere)
                and filiere.upper() in (ep.filiere.upper(), *ep.filiere.upper().split("-"))
            ):
                base = config.ANNALES_DIR / slug(ep.concours, ep.filiere, ep.matiere, annee)
                extension = "txt" if ep.sujet_format == "html" else "pdf"
                return ExamPaths(annee, base / f"sujet.{extension}", base / "rapport.pdf")

    # Les archives enregistrées sous leur identifiant coexistent avec les PDF déjà
    # téléchargés sous la nomenclature historique de l’X.
    if concours in ("X", "X-ENS") and matiere.strip().lower() in _EPREUVES:
        from .banques import BANQUES_EXTERNES

        for ep in BANQUES_EXTERNES:
            if (
                ep.annee != annee
                or ep.concours != concours
                or ep.matiere.lower() != matiere.strip().lower()
                or ep.filiere not in {"MP", "MPI", "PC", "MP-PC", "MP-PC-PSI"}
                or filiere.upper() not in (ep.filiere, *ep.filiere.split("-"))
            ):
                continue
            base = config.ANNALES_DIR / slug(ep.concours, ep.filiere, ep.matiere, annee)
            ancien = chemins_historiques_x(matiere, annee)
            sujet = base / "sujet.pdf"
            rapport = base / "rapport.pdf"
            return ExamPaths(
                annee,
                ancien.sujet if ancien.sujet.is_file() and not sujet.is_file() else sujet,
                ancien.rapport if ancien.rapport.is_file() and not rapport.is_file() else rapport,
            )

    # Les écrits PSI et FUI sont déposés par le registre sous la clé de leur session.
    if concours not in ("X", "X-ENS") or _slugify(filiere) in {"psi", "fui-ff-1", "fui-ff-2"}:
        # Import strictement différé : banques importe slug et construit son registre.
        # Seule une déclaration explicite autorise le texte, jamais un fichier voisin.
        from .banques import format_sujet

        base = config.ANNALES_DIR / slug(concours, filiere, matiere, annee)
        extension = "txt" if format_sujet(concours, filiere, matiere, annee) == "html" else "pdf"
        return ExamPaths(annee, base / f"sujet.{extension}", base / "rapport.pdf")

    return chemins_historiques_x(matiere, annee)


def chemins_historiques_x(matiere: str, annee: int) -> ExamPaths:
    """Chemins des annales suivant la nomenclature historique de l'X."""
    spec = _spec(matiere)
    sousdossier = spec["sousdossier"].format(annee=annee)
    pfx = spec.get("prefixe") or _prefixe(annee, spec["mpmpi"])
    sfx = spec.get("suffixe", "_X")
    base = config.ANNALES_DIR / sousdossier
    sujet = base / f"{annee}_{pfx}_SUJET_{spec['code']}{sfx}.pdf"
    suffixe_rapport = sfx
    if annee in ANNEES_RAPPORTS_MP_REATTRIBUES and spec["code"] in {"MATHS_A", "MATHS_B"}:
        suffixe_rapport = "_BANQUE"
    rapport = base / f"{annee}_{pfx}_RAPPORT_{spec['code']}{suffixe_rapport}.pdf"
    return ExamPaths(annee, sujet, rapport)


def annales_anterieures(
    matiere: str, annee: int, concours: str = "X-ENS", filiere: str = "MP"
) -> list[ExamPaths]:
    """Annales (sujet + rapport présents) de la même épreuve, pour les années < `annee`."""
    out = []
    for y in range(ANNEE_MIN, annee):
        try:
            ce = chemins_epreuve(matiere, y, concours, filiere)
        except ValueError:
            # Certaines compositions de l'X sont connues seulement pour des sessions
            # isolées du registre. Une année sans entrée ne termine pas la recherche.
            continue
        if ce.complet():
            out.append(ce)
    return out


def copie_existante(concours: str, filiere: str, matiere: str, annee: int) -> Path | None:
    """Première copie IA générée disponible pour l'épreuve (data/generated/copies).

    Accepte le préfixe courant `copie_` et l'ancien `corrige_` (rétro-compatibilité avec
    les fichiers générés avant le renommage).
    """
    sg = slug(concours, filiere, matiere, annee)
    candidats = sorted(
        p
        for motif in (f"copie_{sg}_*.md", f"corrige_{sg}_*.md")
        for p in config.COPIES_DIR.glob(motif)
        if not p.name.startswith("analyse_")
    )
    return candidats[0] if candidats else None
