"""Sélection des programmes officiels selon le millésime de l'épreuve.

Réforme 2021 appliquée à partir de la session 2023 : une épreuve d'année
<= config.MILLESIME_BASCULE (2022) utilise le programme 2013 ; au-delà, le 2021,
avec repli sur le 2013 si le 2021 n'est pas disponible localement.

Renvoie des chemins .md (blocs texte, hors plafond de pages de l'API). Si seul le
PDF est présent, il est converti à la volée via le package conversion.
"""

from __future__ import annotations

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
}

# Niveaux de programme (sup, spé) par filière — les fichiers sont nommés
# `programme_<niveau>_<matiere>[_2021].pdf`. Repli MPSI/MP pour toute filière inconnue,
# et repli filière par filière dans `programme_pour_annee` quand un niveau manque.
_FILIERE_NIVEAUX = {
    "MP": ("mpsi", "mp"),
    "MPI": ("mp2i", "mpi"),
    "PC": ("pcsi", "pc"),
    "PSI": ("pcsi", "psi"),
    "MP-PC-PSI": ("mpsi", "mp"),
    # TSI / TPC : un seul document par discipline, couvrant les deux années (cf. manifest).
    "TSI": ("tsi", "tsi"),
    "TPC": ("tpc1", "tpc"),
    "PT": ("ptsi", "pt"),
}

# Filières dont aucun programme officiel n'est au corpus (ATS, BCPST et TB ne sont pas des
# CPGE MPSI/PCSI…) : on renvoie [] plutôt que de laisser le repli injecter le programme MP,
# qui serait un contresens. Le sujet reste au catalogue et la copie reste générable.
_FILIERES_SANS_PROGRAMME = {"ATS", "BCPST", "TB"}


def _normaliser_matiere(matiere: str) -> str:
    cle = matiere.strip().lower()
    if cle in _MATIERE_CODE:
        return _MATIERE_CODE[cle]
    # Préfixe (« Maths A », « Informatique A »…) -> premier mot connu.
    for mot, code in _MATIERE_CODE.items():
        if cle.startswith(mot):
            return code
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


def programme_pour_annee(annee: int, matiere: str = "maths", filiere: str = "MP") -> list[Path]:
    """Programmes MPSI + MP (.md) du bon millésime pour une épreuve de `matiere`/`annee`.

    Repli automatique sur le millésime 2013 quand le 2021 n'est pas disponible.
    """
    if filiere.strip().upper() in _FILIERES_SANS_PROGRAMME:
        return []
    code = _normaliser_matiere(matiere)
    if not code:  # épreuve sans programme officiel (français, langues)
        return []
    year2021 = annee > config.MILLESIME_BASCULE
    niveaux = _FILIERE_NIVEAUX.get(filiere.strip().upper(), ("mpsi", "mp"))
    programmes: list[Path] = []
    for level, repli in zip(niveaux, ("mpsi", "mp"), strict=True):
        p = _resoudre(level, code, year2021)
        if p is None and year2021:
            p = _resoudre(level, code, False)  # repli millésime 2013
        if p is None and code == "info":
            # Hors MP/MPI, « informatique » désigne le tronc commun MP-PC-PSI-PT, pas
            # l'option informatique de la MP : ce repli passe AVANT le repli filière, qui
            # servirait sinon le programme de l'option (contresens de périmètre).
            p = _resoudre(level, "info-tc", year2021) or _resoudre("mp", "info-tc", year2021)
        if p is None and level != repli:
            p = _resoudre(repli, code, year2021)  # repli filière (MP fait foi)
        if p is None and code == "chimie":
            # Seule la PC a un programme de chimie séparé : ailleurs (chimie MP, PSI…) la
            # chimie est une partie du document officiel « Physique-chimie » de la filière.
            p = _resoudre(level, "physique", year2021)
        if p is not None and p not in programmes:  # TSI : sup et spé pointent le même document
            programmes.append(p)
    return programmes
