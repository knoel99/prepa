"""Sélection des programmes officiels selon le millésime de l'épreuve.

Réforme 2021 appliquée à partir de la session 2023 : une épreuve d'année
<= config.MILLESIME_BASCULE (2022) utilise le programme 2013 ; au-delà, le 2021,
avec repli sur le 2013 du même niveau si le 2021 n'est pas disponible.
Jamais de repli sur le programme d'une autre filière.

Renvoie des chemins .md (blocs texte, hors plafond de pages de l'API). Si seul le
PDF est présent, il est converti à la volée via le package conversion.
"""

from __future__ import annotations

import hashlib
import warnings
from pathlib import Path

from .. import config

# Normalisation matière -> code de fichier programme.
_MATIERE_CODE = {
    "maths": "maths",
    "mathematiques": "maths",
    "mathématiques": "maths",
    "maths a": "maths",
    "maths b": "maths",
    "maths c": "maths",
    "maths d": "maths",
    "physique": "physique",
    "physique-chimie": "physique",
    "info": "info",
    "informatique": "info",
    "informatique a": "info",
    # Info B est l'épreuve de tronc commun MP-PC-PSI : son programme n'est pas
    # l'option informatique de la MP mais le tronc commun (fichier `info-tc`).
    "informatique b": "info-tc",
    # Idem aux Mines-Ponts : l'« informatique commune » MP/PC/PSI relève du tronc commun.
    "informatique commune": "info-tc",
    "informatique c": "info",
    "chimie": "chimie",
    # Banques hors X : intitulés numérotés (« Mathématiques 2 », « Physique 1 ») — captés
    # par le repli sur préfixe — et épreuves de sciences industrielles.
    "si": "si",
    "sciences industrielles": "si",
    "sciences de l'ingenieur": "si",
    "sciences de l'ingénieur": "si",
    # La « modélisation » du CCINP est de la physique-chimie en PC/TPC, de l'ingénierie
    # numérique en PSI/TSI : la clé la plus longue est testée d'abord (ordre d'insertion).
    "modélisation de systèmes physiques": "physique",
    "modelisation": "si",
    "modélisation": "si",
    # ECG : deux programmes de maths distincts, plus les disciplines du concours.
    # La clé la plus longue gagne dans `_normaliser_matiere` (tri par longueur).
    "maths approfondies": "maths-approfondies",
    "mathématiques approfondies": "maths-approfondies",
    "maths appliquées": "maths-appliquees",
    "maths appliquees": "maths-appliquees",
    "mathématiques appliquées": "maths-appliquees",
    "esh": "esh",
    "hggmc": "hggmc",
    "management et sciences de gestion": "management",
    "management": "management",
    "économie-droit": "eco-droit",
    "economie-droit": "eco-droit",
    "éco-droit": "eco-droit",
    "eco-droit": "eco-droit",
    "sciences de la vie et de la terre": "svt",
    "svt": "svt",
    "biotechnologies": "biotech",
    "génie des procédés": "procedes",
    "genie des procedes": "procedes",
    # Épreuves sans programme officiel de CPGE exploitable (le « programme » de français
    # est un thème annuel, celui de LV n'existe pas) : catalogue oui, injection non.
    # Code vide ⇒ `programme_pour_annee` renvoie [] au lieu de lever.
    "francais": "",
    "français": "",
    "philosophie": "",
    "redaction": "",
    "rédaction": "",
    "langue vivante": "",
    "lv1": "",
    "lv2": "",
    "anglais": "",
    "allemand": "",
    "espagnol": "",
    # ECG / ECT : épreuves de culture et d'expression sans BO. La culture générale a un
    # thème annuel (« Juger » en 2025-2026), non déposé dans le corpus ; la synthèse et le
    # résumé de texte n'ont pas de programme. Catalogue oui, injection non (liste vide).
    "culture générale": "",
    "culture generale": "",
    "synthèse de textes": "",
    "synthese de textes": "",
    "étude et synthèse de textes": "",
    "etude et synthese de textes": "",
    "résumé de texte": "",
    "resume de texte": "",
}

# Disciplines ECG / ECT dont le BO est un seul document « 1re et 2de années », déposé sous
# le niveau de première année (`programme_ecg1_esh_2021`, `programme_ect1_management_2021`…) :
# aucun fichier de seconde année n'est attendu.
_DOCUMENT_DEUX_ANNEES = {"esh", "hggmc", "eco-droit", "management"}

# Niveaux de programme (sup, spé) par filière — les fichiers sont nommés
# `programme_<niveau>_<matiere>[_2021].pdf`. Une filière absente de cette table
# ne reçoit aucun document (avertissement), jamais le programme MP.
_FILIERE_NIVEAUX = {
    "MP": ("mpsi", "mp"),
    "MPI": ("mp2i", "mpi"),
    "PC": ("pcsi", "pc"),
    "PSI": ("pcsi", "psi"),
    "MP-PC-PSI": ("mpsi", "mp"),
    # TSI : tsi1 = première année, tsi = seconde année (nom historique du manifeste).
    # Info et SII TSI sont des PDF « deux années » déposés sous le niveau tsi.
    "TSI": ("tsi1", "tsi"),
    "TPC": ("tpc1", "tpc"),
    "PT": ("ptsi", "pt"),
    # BCPST, TB, ECG, ECT : première année puis seconde.
    # ATS : le sigle nu injecte maths, physique et informatique du JO du
    # 23 août 2025 (ingénierie industrielle). Le génie civil a le même texte
    # sur ces trois annexes. Les SII et les métiers de la chimie restent sous
    # ATS-II, ATS-GC et ATS-CHIMIE.
    "BCPST": ("bcpst1", "bcpst2"),
    "TB": ("tb1", "tb2"),
    "ATS": ("ats", "ats"),
    "ATS-II": ("ats-ii", "ats-ii"),
    "ATS-GC": ("ats-gc", "ats-gc"),
    "ATS-CHIMIE": ("ats-chimie", "ats-chimie"),
    "ECG": ("ecg1", "ecg2"),
    "ECT": ("ect1", "ect2"),
}

# Plus aucune filière couverte n'y figure : un programme manquant avertit et renvoie
# les seuls documents de la filière, au lieu du programme MP. La table reste le point
# d'extension si une filière du catalogue ne doit rien injecter.
_FILIERES_SANS_PROGRAMME: set[str] = set()


def _normaliser_matiere(matiere: str) -> str:
    cle = matiere.strip().lower()
    if cle in _MATIERE_CODE:
        return _MATIERE_CODE[cle]
    # « Maths 2 approfondies » ne commence pas par la clé « maths approfondies ».
    if "math" in cle and "approfond" in cle:
        return "maths-approfondies"
    if "math" in cle and "appliqu" in cle:
        return "maths-appliquees"
    # Préfixe (« Maths A », « Informatique A »…) : la clé la plus longue gagne.
    for mot in sorted(_MATIERE_CODE, key=len, reverse=True):
        if cle.startswith(mot):
            return _MATIERE_CODE[mot]
    raise ValueError(f"matière inconnue pour la sélection du programme : {matiere!r}")


def _resoudre(level: str, code: str, year2021: bool) -> Path | None:
    """Renvoie le .md du programme (level ∈ {mpsi, mp}), converti du PDF si besoin."""
    suffixe = "_2021" if year2021 else ""
    base = config.PROGRAMMES_DIR / f"programme_{level}_{code}{suffixe}"
    md, pdf = base.with_suffix(".md"), base.with_suffix(".pdf")
    if md.exists():
        return md
    if pdf.exists():
        from ..conversion import to_markdown  # import tardif : évite un cycle au chargement

        return to_markdown(pdf)
    return None


def _empreinte(md: Path | str) -> str:
    """Empreinte du document officiel : celle du PDF source s'il est là, sinon du .md.

    Un document « deux années » (SII PTSI-PT, SII PCSI-PSI, informatique PTSI-PT,
    physique-chimie TSI2 déposée aussi en chimie) est déposé sous deux noms : même PDF,
    mais deux .md issus de deux passages d'OCR, pas forcément identiques à l'octet.
    """
    md = Path(md)
    for cible in (md.with_suffix(".pdf"), md):
        if cible.is_file():
            return hashlib.sha256(cible.read_bytes()).hexdigest()
    return str(md)  # document absent du disque : le chemin tient lieu d'identité


def _resoudre_info_tc(niveaux: tuple[str, ...], year2021: bool) -> Path | None:
    """Tronc commun d'informatique, uniquement parmi les niveaux de la filière."""
    for candidat in niveaux:
        p = _resoudre(candidat, "info-tc", year2021)
        if p is None and year2021:
            p = _resoudre(candidat, "info-tc", False)
        if p is not None:
            return p
    return None


def programme_pour_annee(annee: int, matiere: str = "maths", filiere: str = "MP") -> list[Path]:
    """Programmes sup + spé (.md) du bon millésime pour une épreuve.

    Repli sur le millésime 2013 du même niveau si le 2021 manque. Une filière
    inconnue, ou un niveau dont le fichier manque, n'hérite jamais du programme MP :
    la liste ne contient que les documents trouvés, et un avertissement signale le trou.
    """
    filiere_cle = filiere.strip().upper()
    if filiere_cle in _FILIERES_SANS_PROGRAMME:
        return []
    code = _normaliser_matiere(matiere)
    if not code:  # épreuve sans programme officiel (français, langues)
        return []
    niveaux = _FILIERE_NIVEAUX.get(filiere_cle)
    if niveaux is None:
        warnings.warn(
            f"filière {filiere_cle} sans programme : aucun document injecté",
            stacklevel=2,
        )
        return []
    if code in _DOCUMENT_DEUX_ANNEES:
        niveaux = niveaux[:1]
    year2021 = annee > config.MILLESIME_BASCULE
    programmes: list[Path] = []
    empreintes: set[str] = set()
    manquants: list[str] = []
    for level in niveaux:
        p = _resoudre(level, code, year2021)
        if p is None and year2021:
            p = _resoudre(level, code, False)  # repli millésime 2013, même niveau
        if p is None and code in {"info", "info-tc"}:
            # Tronc commun, puis le même code sous un autre niveau de CETTE filière
            # (un PDF « deux années » déposé une seule fois). Jamais `programme_mp_*`
            # si mp n'est pas un niveau de la filière.
            p = _resoudre_info_tc(niveaux, year2021)
            if p is None:
                for candidat in niveaux:
                    if candidat == level:
                        continue
                    p = _resoudre(candidat, code, year2021)
                    if p is None and year2021:
                        p = _resoudre(candidat, code, False)
                    if p is not None:
                        break
        if p is None and code == "chimie":
            # Seule la PC a un programme de chimie séparé : ailleurs la chimie est
            # une partie du document « Physique-chimie » du même niveau.
            p = _resoudre(level, "physique", year2021)
            if p is None and year2021:
                p = _resoudre(level, "physique", False)
        if p is None:
            manquants.append(level)
        elif p not in programmes:  # TSI, ATS : sup et spé pointent le même document
            empreinte = _empreinte(p)
            if empreinte not in empreintes:  # même document officiel sous deux noms
                empreintes.add(empreinte)
                programmes.append(p)
    if manquants:
        vus = ", ".join(dict.fromkeys(manquants))
        warnings.warn(
            f"programme {code} absent pour {filiere_cle} ({vus}) : "
            "pas de repli sur une autre filière",
            stacklevel=2,
        )
    return programmes
