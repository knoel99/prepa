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
    "première composition de mathématiques": "maths",
    "deuxième composition de mathématiques": "maths",
    "maths a": "maths",
    "maths b": "maths",
    "maths c": "maths",
    "maths d": "maths",
    "physique": "physique",
    "composition de physique": "physique",
    "composition de physique et sciences de l’ingénieur": "physique+si",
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
    "grec ancien (le2)": "",
    "latin (le2)": "",
    "grec (langue étrangère b)": "",
    "latin (langue étrangère b)": "",
    "lv1": "",
    "lv2": "",
    "anglais": "",
    "allemand": "",
    "arabe": "",
    "espagnol": "",
    "chinois": "",
    "hébreu": "",
    "hebreu": "",
    "japonais": "",
    "polonais": "",
    "italien": "",
    "portugais": "",
    "russe": "",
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
    "contraction de texte": "",
    # BCPST / TB (Agro-Véto, G2E, ENS) : la biologie et la géologie relèvent du programme
    # de SVT ; humanités et composition française n'ont pas de programme injectable.
    "biologie": "svt",
    "géologie": "svt",
    "geologie": "svt",
    "sciences de la terre": "svt",
    "humanités": "",
    "humanites": "",
    "composition de français": "",
    "composition de francais": "",
    "lvf allemand, anglais, arabe": "",
    "lvf espagnol, italien, portugais, russe": "",
    "composition française": "",
    "composition francaise": "",
    "algorithmique et informatique": "info",
    "méthodes de calcul et raisonnement": "maths",
    "methodes de calcul et raisonnement": "maths",
    # ENS MP-MPI : l'informatique fondamentale relève de l'option informatique.
    "informatique fondamentale": "info",
    # Deux programmes pour une épreuve (codes joints par « + », cf. `codes_matiere`).
    "physique et si": "physique+si",
    "physique et sciences de l'ingénieur": "physique+si",
    "modélisation mathématique et informatique": "maths+info",
    "modelisation mathematique et informatique": "maths+info",
    # ATS : épreuve de l'option génie civil, SI de l'ATS-GC (`_NIVEAUX_MATIERE`).
    "génie civil": "si",
    "genie civil": "si",
}

# Épreuve d'option : (filière, matière en minuscules) → niveaux de son programme. Au concours
# ATS, « Sciences industrielles » est l'épreuve de l'option ingénierie industrielle (SII de
# l'ATS-II) et « Génie civil » celle de l'option génie civil (SII de l'ATS-GC).
_NIVEAUX_MATIERE: dict[tuple[str, str], tuple[str, ...]] = {
    ("ATS", "sciences industrielles"): ("ats-ii",),
    ("ATS", "génie civil"): ("ats-gc",),
    ("ATS", "genie civil"): ("ats-gc",),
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


# Concours de l'enseignement : le niveau de programme dépend du concours (et du format bac+3 du
# CAPES, porté par la matière), la discipline est la filière du registre (Maths, Physique,
# Chimie). Programmes de la session 2026, suffixe `_2026` quelle que soit l'année de l'épreuve.
_NIVEAUX_2026 = {"agreg", "capes", "capes-bac3"}


def niveau_enseignement(concours: str, matiere: str = "") -> str | None:
    """Niveau de programme d'un concours de l'enseignement, None pour toute autre banque."""
    cle = concours.strip().lower().replace("é", "e")
    if cle == "agregation":
        return "agreg"
    if cle == "capes":
        return "capes-bac3" if "bac+3" in matiere.lower() else "capes"
    return None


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
    suffixe = "_2026" if level in _NIVEAUX_2026 else "_2021" if year2021 else ""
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


def niveaux_filiere(filiere: str) -> tuple[str, ...] | None:
    """Niveaux (sup, spé) d'une filière ; une filière composée prend sa première composante.

    « MP-MPI » (Centrale Maths 1/2, ENS Maths C, informatique fondamentale) reçoit ainsi le
    programme MP, « MP-PC-PSI-TSI » celui de la MP : jamais le programme d'une filière qui
    n'en est pas une composante. None : filière hors table (aucun document).
    """
    cle = filiere.strip().upper()
    if cle in _FILIERE_NIVEAUX:
        return _FILIERE_NIVEAUX[cle]
    for composante in cle.split("-"):
        if composante in _FILIERE_NIVEAUX:
            return _FILIERE_NIVEAUX[composante]
    return None


def codes_matiere(matiere: str, filiere: str = "") -> list[tuple[str, tuple[str, ...] | None]]:
    """Codes de programme d'une matière, chacun avec ses niveaux propres (None : ceux de la
    filière). Liste vide : épreuve sans programme officiel (français, langues, humanités).

    « Physique et SI » (X MP) et « Modélisation mathématique et informatique » (BCPST)
    portent sur deux programmes (codes `physique+si`, `maths+info`). `_NIVEAUX_MATIERE`
    désigne le niveau d'une épreuve d'option (ATS : SI → ATS-II, génie civil → ATS-GC).
    Lève ValueError pour une matière hors table.
    """
    code = _normaliser_matiere(matiere)
    if not code:
        return []
    surcharge = _NIVEAUX_MATIERE.get((filiere.strip().upper(), matiere.strip().lower()))
    return [(c, surcharge) for c in code.split("+")]


def selection(
    annee: int, matiere: str, filiere: str, trouver, identite=lambda doc: doc, concours: str = ""
):
    """Résolution commune au moteur (disque) et au prompt public (liens du manifeste).

    `trouver(niveau, code, millesime_2021)` rend le document ou None ; `identite(doc)` sert
    à dédoublonner (même document officiel sous deux noms). Renvoie `(documents,
    manquants)`, `manquants` = [(code, niveau)], ou None si aucun programme n'est attendu
    (matière sans programme, filière hors table). Replis : millésime 2013 du même niveau ;
    tronc commun puis autre niveau de la filière pour l'informatique ; physique-chimie du
    même niveau pour la chimie. Jamais une autre filière.
    """
    filiere_cle = filiere.strip().upper()
    if filiere_cle in _FILIERES_SANS_PROGRAMME:
        return None
    niveau_ens = niveau_enseignement(concours, matiere)
    if niveau_ens:  # agrégation, CAPES : la filière est la discipline, la matière est une épreuve
        niveaux_base = (niveau_ens,)
        matiere = filiere
    else:
        niveaux_base = niveaux_filiere(filiere_cle)
    if niveaux_base is None:  # concours hors CPGE (agrégation, CAPES, post-bac) : catalogue seul
        return None
    codes = codes_matiere(matiere, filiere_cle)
    if not codes:
        return None
    year2021 = annee > config.MILLESIME_BASCULE

    def avec_repli(level: str, code: str):
        doc = trouver(level, code, year2021)
        if doc is None and year2021:
            doc = trouver(level, code, False)  # repli millésime 2013, même niveau
        return doc

    def premier(niveaux, code: str, sauf: str | None = None):
        for n in niveaux:
            if n != sauf and (doc := avec_repli(n, code)) is not None:
                return doc
        return None

    documents: list = []
    vus: set = set()
    manquants: list[tuple[str, str]] = []
    for code, surcharge in codes:
        niveaux = surcharge or niveaux_base
        if code in _DOCUMENT_DEUX_ANNEES:
            niveaux = niveaux[:1]
        for level in niveaux:
            doc = avec_repli(level, code)
            if doc is None and code in {"info", "info-tc"}:
                # Tronc commun, puis le même code sous un autre niveau de CETTE filière
                # (un PDF « deux années » déposé une seule fois). Jamais `programme_mp_*`
                # si mp n'est pas un niveau de la filière.
                doc = premier(niveaux, "info-tc") or premier(niveaux, code, sauf=level)
            if doc is None and code == "chimie":
                # Seule la PC a un programme de chimie séparé : ailleurs la chimie est
                # une partie du document « Physique-chimie » du même niveau.
                doc = avec_repli(level, "physique")
            if doc is None:
                manquants.append((code, level))
                continue
            cle = identite(doc)
            if cle not in vus:  # TSI, ATS : sup et spé pointent le même document
                vus.add(cle)
                documents.append(doc)
    return documents, manquants


def _matiere_connue(matiere: str) -> bool:
    """Vrai si la matière a un code de programme (faux, sans lever, hors table)."""
    try:
        return bool(codes_matiere(matiere))
    except ValueError:
        return False


def programme_pour_annee(
    annee: int, matiere: str = "maths", filiere: str = "MP", concours: str = ""
) -> list[Path]:
    """Programmes sup + spé (.md) du bon millésime pour une épreuve.

    Repli sur le millésime 2013 du même niveau si le 2021 manque. Une filière
    inconnue, ou un niveau dont le fichier manque, n'hérite jamais du programme MP :
    la liste ne contient que les documents trouvés, et un avertissement signale le trou.
    Matière sans programme officiel (français, langues, humanités) : liste vide.
    """
    filiere_cle = filiere.strip().upper()
    resultat = selection(
        annee,
        matiere,
        filiere_cle,
        lambda level, code, y: _resoudre(level, code, y),  # par le nom : les tests le remplacent
        _empreinte,
        concours,
    )
    if resultat is None:
        if niveaux_filiere(filiere_cle) is None and _matiere_connue(matiere):
            warnings.warn(
                f"filière {filiere_cle} sans programme : aucun document injecté",
                stacklevel=2,
            )
        return []
    programmes, manquants = resultat
    for code in dict.fromkeys(c for c, _ in manquants):
        vus = ", ".join(dict.fromkeys(n for c, n in manquants if c == code))
        warnings.warn(
            f"programme {code} absent pour {filiere_cle} ({vus}) : "
            "pas de repli sur une autre filière",
            stacklevel=2,
        )
    return programmes
