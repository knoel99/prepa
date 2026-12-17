"""Correcteur **déterministe** pour le benchmark de capacité (réponses fermées).

C'est l'opposé méthodologique de `comparer`/`evaluer` (juge-LLM, subjectif) : ici une
réponse de modèle est confrontée à une **vérité-terrain** par une fonction pure, sans appel
modèle. C'est la brique qui permet de transformer le projet en benchmark de *capacité*
(façon Humanity's Last Exam) plutôt que de *qualité de génération*.

Quatre types de réponse, chacun avec sa règle de comparaison :

| type      | exemple de `reponse`     | règle d'égalité                                    |
|-----------|--------------------------|----------------------------------------------------|
| `numeric` | `"3.14159"`, `"\\frac12"` | écart numérique ≤ tolérance (valeur flottante)     |
| `expr`    | `"2*x+1"`, `"e^{i\\pi}"`  | équivalence symbolique (sympy : simplify(a-b)==0)  |
| `exact`   | `"oui"`, `"S_4"`          | égalité de chaînes normalisées                     |
| `choix`   | `"B"`                     | même lettre de QCM                                  |

Toutes les fonctions sont **pures et hors-ligne** : elles n'ouvrent aucun fichier et
n'appellent aucun modèle. Le module `capacite` les pilote (extraction → correction → score).
sympy est optionnel : sans lui, `numeric`/`expr` retombent sur la comparaison de chaînes
normalisée (et le signalent), pour que le grader reste utilisable en environnement minimal.

Variante rédactionnelle (fin du module) : une dissertation n'a pas de vérité-terrain ; seuls
le compte des mots et les pénalités chiffrées des rapports (longueur, orthographe) sont
déterministes. Le fond est noté par `benchmark.grade` (docs/BAREME-DISSERTATION.md).
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from ..provenance import LIGNE_SIGNATURE, LIGNE_TABLEAU

try:  # sympy est optionnel (extra [capacite]) — dégradation contrôlée s'il manque.
    import sympy
    from sympy.parsing.sympy_parser import (
        implicit_application,
        implicit_multiplication,
        parse_expr,
        standard_transformations,
    )

    _SYMPY = True
    # On insère la multiplication implicite (2x, (a)(b)) SANS `split_symbols` : ce dernier
    # découperait les noms de fonctions multi-lettres (ln → l*n), ce qu'on ne veut pas.
    _TRANSFOS = standard_transformations + (implicit_multiplication, implicit_application)
    # Espace de noms de `parse_expr` : celui de `from sympy import *`, SANS les fonctions
    # intégrées de Python. Sinon `eval(chr(95)+…)`, écrit en lettres, chiffres et
    # parenthèses, passe la liste blanche et exécute du code.
    _ESPACE = {nom: getattr(sympy, nom) for nom in sympy.__all__}
    _ESPACE["__builtins__"] = {}
except Exception:  # pragma: no cover - chemin de repli sans sympy
    _SYMPY = False

TYPES = ("numeric", "expr", "exact", "choix")


@dataclass(frozen=True)
class Correction:
    """Verdict d'une question : correct ou non, avec la réponse extraite et un motif."""

    correct: bool
    extrait: str | None  # la réponse extraite de la copie (None si introuvable)
    motif: str  # explication courte et traçable


# --- Extraction de la réponse finale -------------------------------------------------------

# Marqueur explicite demandé au modèle, insensible à la casse et aux accents usuels.
_MARQUEUR = re.compile(r"(?:r[ée]ponse(?:\s+finale)?)\s*[:=]\s*(.+)", re.IGNORECASE)


def _extraire_boxed(texte: str) -> str | None:
    """Renvoie le contenu du DERNIER \\boxed{...} en gérant les accolades imbriquées."""
    cle = r"\boxed{"
    debut = texte.rfind(cle)
    if debut == -1:
        return None
    i = debut + len(cle)
    profondeur = 1
    contenu = []
    while i < len(texte) and profondeur > 0:
        c = texte[i]
        if c == "{":
            profondeur += 1
        elif c == "}":
            profondeur -= 1
            if profondeur == 0:
                break
        contenu.append(c)
        i += 1
    return "".join(contenu) if profondeur == 0 else None


def extraire_reponse(texte: str) -> str | None:
    """Extrait la réponse finale d'une copie : \\boxed{...}, sinon « Réponse : … », sinon None.

    On privilégie \\boxed (consigne donnée au modèle), puis le marqueur textuel sur la
    dernière ligne qui en porte un. Aucune extraction « best-effort » sur du texte libre :
    une réponse non balisée compte comme absente, ce qui pénalise — à raison — un modèle qui
    n'a pas conclu dans le format imposé.
    """
    if not texte:
        return None
    boxed = _extraire_boxed(texte)
    if boxed is not None:
        return boxed.strip()
    dernier = None
    for m in _MARQUEUR.finditer(texte):
        dernier = m.group(1)
    if dernier is not None:
        # Coupe à la fin de ligne et retire la ponctuation terminale.
        return dernier.splitlines()[0].strip().rstrip(".")
    return None


# --- Normalisation des chaînes -------------------------------------------------------------

_LATEX_POUBELLE = (
    (r"\left", ""),
    (r"\right", ""),
    (r"\,", ""),
    (r"\!", ""),
    (r"\;", ""),
    (r"\displaystyle", ""),
    (r"\dfrac", r"\frac"),
    (r"\tfrac", r"\frac"),
)


def normaliser(s: str) -> str:
    """Normalise une chaîne pour la comparaison `exact` : delimiteurs, espaces, casse."""
    s = s.strip()
    for delim in ("$$", "$", r"\(", r"\)", r"\[", r"\]"):
        s = s.replace(delim, "")
    for avant, apres in _LATEX_POUBELLE:
        s = s.replace(avant, apres)
    s = s.replace(" ", "").rstrip(".").lower()
    return s


# --- Conversion LaTeX → expression sympy ---------------------------------------------------

_FRAC = re.compile(r"\\frac\{([^{}]*)\}\{([^{}]*)\}")
_SQRT = re.compile(r"\\sqrt\{([^{}]*)\}")
# Fonctions LaTeX usuelles : on retire le backslash (\ln → ln) pour que sympy les parse.
_FONCTIONS = re.compile(
    r"\\(arcsin|arccos|arctan|sinh|cosh|tanh|sin|cos|tan|cot|sec|csc|ln|log|exp|sqrt)\b"
)


def _latex_vers_sympy(s: str) -> str:
    """Réécrit un sous-ensemble courant de LaTeX en syntaxe parsable par sympy.

    Couvre \\frac, \\sqrt, \\pi, \\cdot/\\times, ^ et les delimiteurs ; volontairement
    limité (pas de parseur LaTeX complet). Les cas non couverts échouent au parsing et
    sont traités comme « non comparables symboliquement » par l'appelant.
    """
    for delim in ("$$", "$", r"\(", r"\)", r"\[", r"\]", r"\left", r"\right", r"\,"):
        s = s.replace(delim, "")
    for _ in range(5):  # déroule quelques niveaux de \frac/\sqrt imbriqués.
        nouveau = _FRAC.sub(r"((\1)/(\2))", s)
        nouveau = _SQRT.sub(r"sqrt(\1)", nouveau)
        if nouveau == s:
            break
        s = nouveau
    # Espace avant le nom : le backslash servait de séparateur (2x\ln → 2x ln, pas 2xln).
    s = _FONCTIONS.sub(r" \1", s)
    s = (
        s.replace(r"\cdot", "*")
        .replace(r"\times", "*")
        .replace(r"\pi", "pi")
        # Écritures Unicode courantes : sinon la liste blanche les refuse.
        .replace("π", "pi")
        .replace("−", "-")
        .replace("×", "*")
        .replace("·", "*")
        .replace("^", "**")
        .replace("{", "(")
        .replace("}", ")")
    )
    return " ".join(s.split())


# parse_expr fait un eval : seuls ces caractères passent (ni `_`, ni guillemet, ni `[`, ni `:`),
# ce qui interdit __import__, l'accès aux attributs privés et les littéraux de chaîne.
_SUR = re.compile(r"[A-Za-z0-9 +\-*/^().,=]*")


def _sympifier(s: str):
    """Parse une chaîne (éventuellement LaTeX) en expression sympy, ou lève."""
    expr = _latex_vers_sympy(s)
    if not _SUR.fullmatch(expr):
        raise ValueError(f"caractère interdit dans l'expression : {expr!r}")
    return parse_expr(expr, global_dict=dict(_ESPACE), transformations=_TRANSFOS, evaluate=True)


# --- Graders par type ----------------------------------------------------------------------


def _grade_numeric(pred: str, gold: str, tolerance: float) -> Correction:
    if not _SYMPY:
        ok = normaliser(pred) == normaliser(gold)
        return Correction(ok, pred, f"sympy absent → comparaison de chaînes ({'=' if ok else '≠'})")
    try:
        vp = float(_sympifier(pred).evalf())
        vg = float(_sympifier(gold).evalf())
    except Exception as exc:
        return Correction(False, pred, f"valeur non numérique : {exc}")
    ecart = abs(vp - vg)
    ok = ecart <= tolerance  # tolérance ABSOLUE : à régler selon l'échelle de la réponse.
    return Correction(
        ok, pred, f"|{vp:g} − {vg:g}| = {ecart:.3g} {'≤' if ok else '>'} {tolerance:g}"
    )


def _grade_expr(pred: str, gold: str) -> Correction:
    if not _SYMPY:
        ok = normaliser(pred) == normaliser(gold)
        return Correction(ok, pred, f"sympy absent → comparaison de chaînes ({'=' if ok else '≠'})")
    try:
        diff = sympy.simplify(_sympifier(pred) - _sympifier(gold))
        ok = diff == 0
        return Correction(
            bool(ok), pred, "équivalence symbolique" if ok else f"écart symbolique : {diff}"
        )
    except Exception as exc:
        ok = normaliser(pred) == normaliser(gold)
        return Correction(
            ok, pred, f"parsing symbolique impossible ({exc}) → chaînes ({'=' if ok else '≠'})"
        )


def _grade_exact(pred: str, gold: str) -> Correction:
    ok = normaliser(pred) == normaliser(gold)
    return Correction(ok, pred, f"chaînes normalisées {'=' if ok else '≠'}")


# Lettre de QCM ISOLÉE (entourée de non-lettres) — évite d'attraper le « a » de « la ».
_LETTRE = re.compile(r"(?<![A-Za-z])[A-Ea-e](?![A-Za-z])")


def _lettre_choix(s: str) -> str | None:
    """Dernière lettre de QCM isolée de la chaîne (la conclusion vient en dernier)."""
    trouve = _LETTRE.findall(s)
    return trouve[-1].upper() if trouve else None


def _grade_choix(pred: str, gold: str) -> Correction:
    lp, lg = _lettre_choix(pred), _lettre_choix(gold)
    if lp is None or lg is None:
        return Correction(False, pred, "lettre de QCM introuvable")
    ok = lp == lg
    return Correction(ok, lp, f"{lp} {'=' if ok else '≠'} {lg}")


def corriger_reponse(
    type_: str, extrait: str | None, gold: str, tolerance: float = 1e-6
) -> Correction:
    """Corrige UNE réponse extraite contre la vérité-terrain selon le type de question."""
    if type_ not in TYPES:
        raise ValueError(f"type inconnu : {type_!r} (attendu : {', '.join(TYPES)})")
    if extrait is None:
        return Correction(False, None, "aucune réponse finale détectée (\\boxed / « Réponse : »)")
    if type_ == "numeric":
        return _grade_numeric(extrait, gold, tolerance)
    if type_ == "expr":
        return _grade_expr(extrait, gold)
    if type_ == "choix":
        return _grade_choix(extrait, gold)
    return _grade_exact(extrait, gold)


def corriger_copie(type_: str, copie: str, gold: str, tolerance: float = 1e-6) -> Correction:
    """Extrait la réponse finale d'une copie complète puis la corrige (extraction + grading)."""
    return corriger_reponse(type_, extraire_reponse(copie), gold, tolerance)


# --- Variante rédactionnelle : ce qui se compte sans juge ------------------------------------
#
# Une dissertation ou une synthèse n'a pas de réponse fermée : le fond relève du juge
# (`benchmark.grade`, barème docs/BAREME-DISSERTATION.md). Restent déterministes les
# pénalités chiffrées que publient les rapports, ici celles du rapport BCE 2025 « Étude et
# synthèse de textes » (ESCP BS / HEC Paris) : longueur de 300 mots ± 10 %, 1 point par
# tranche de 10 mots manquants ou en excès ; orthographe, 1 point toutes les trois fautes,
# 4 points au plus ; les noms des auteurs du corpus comptent pour un mot.

_MOT = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:[-–][0-9A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")
_ANNONCE_MOTS = re.compile(r"^\s*\*?\(\s*\d[\d\s  ]*\s*mots\s*\)\*?\s*$", re.I)
_LIBELLE_PROBLEMATIQUE = re.compile(r"^\s*\*\*Probl[ée]matique\*\*\s*:\s*", re.I)


# Repères de décompte que le candidat pose dans sa copie (rapport BCE 2025 : « // » tous les
# 50 mots, parfois suivi du cumul) : « // », « // (100) », ou un cumul seul « (50) ». Un cumul
# seul n'est reconnu que s'il est un multiple de 50 inférieur à 1 000, pour ne pas effacer une
# date ou un nombre du texte entre parenthèses (« (1872) », « (3) »).
_REPERE_BARRES = re.compile(r"//(?:\s*\(\s*\d{1,4}\s*\))?")
_REPERE_CUMUL = re.compile(r"(?<![\w(])\(\s*([1-9]\d{0,2})\s*\)(?![\w)])")
_LIGNE_GRAS = re.compile(r"\*\*[^*]+\*\*")


def _sans_reperes(ligne: str) -> str:
    ligne = _REPERE_BARRES.sub(" ", ligne)
    return _REPERE_CUMUL.sub(lambda m: " " if int(m.group(1)) % 50 == 0 else m.group(0), ligne)


def _texte_compte(texte: str, gabarit: str = "synthese", resume: bool = False) -> str:
    """Corps d'une copie Markdown à compter (docs/CORRIGES.md, « Décompte des mots »).

    Toujours retirés : titres `#`, mention « rédigé par IA », signatures éditoriales, séparateurs
    et annonce « (N mots) ». Gabarit `synthese` : les repères de décompte (`//`, `// (100)`, `(50)`)
    aussi. La ligne `**Problématique** : …` perd son libellé et sa question compte : c'est la
    question initiale d'une synthèse, comptée par le jury (rapport BCE 2025). Résumé de texte
    (`resume`) : il n'a pas de question initiale, la ligne `**Problématique**` est donc
    retirée entière, ainsi que le titre éventuel, reconnu seulement comme première ligne du
    corps entièrement en gras (`**Titre**` ; le sujet ECRICOME exclut le titre du décompte).
    """
    synthese = gabarit == "synthese"
    gardees: list[str] = []
    for ligne in texte.splitlines():
        brute = ligne.strip()
        if brute.startswith("#") or _ANNONCE_MOTS.match(brute) or LIGNE_SIGNATURE.fullmatch(brute):
            continue
        if LIGNE_TABLEAU.fullmatch(brute):  # tableau des modèles (rôle, modèle, réglages, date)
            continue
        if re.fullmatch(r"(\*\s*){3,}|-{3,}|_{3,}", brute):
            continue
        if re.fullmatch(r"\*[^*].*\*", brute) and "rédigé par IA" in brute:
            continue
        if synthese and resume:
            if _LIBELLE_PROBLEMATIQUE.match(brute):
                continue
            if brute and not any(g.strip() for g in gardees) and _LIGNE_GRAS.fullmatch(brute):
                continue
        ligne = _LIBELLE_PROBLEMATIQUE.sub("", ligne)
        gardees.append(_sans_reperes(ligne) if synthese else ligne)
    return "\n".join(gardees)


def compter_mots(
    texte: str, auteurs: tuple[str, ...] = (), gabarit: str = "synthese", resume: bool = False
) -> int:
    """Nombre de mots d'une copie (Markdown accepté), hors balisage (`_texte_compte`).

    Convention : un mot est une suite de lettres ou de chiffres ; un trait d'union ne coupe
    pas (« peut-être » = 1) ; une apostrophe coupe (« l'homme » = 2), comme le décompte des
    jurys BCE et ECRICOME. Le rapport BCE 2025 fixe la règle des auteurs : chaque nom de
    `auteurs` (« George Sand », « Marielle Macé ») compte pour un mot, prénom compris ou non.
    """
    corps = _texte_compte(texte, gabarit, resume)
    for nom in sorted(auteurs, key=len, reverse=True):
        if nom.strip():
            corps = re.sub(rf"(?<!\w){re.escape(nom.strip())}(?!\w)", "Auteur", corps)
    return len(_MOT.findall(corps))


def penalite_longueur(mots: int, cible: int = 300, tolerance: float = 0.10, pas: int = 10) -> int:
    """Points retirés pour la longueur : 1 par tranche (entamée) de `pas` mots hors tolérance.

    Rapport BCE 2025 (synthèse, 300 mots) : 270–330 mots sans pénalité ; 331–340 ou 260–269
    → 1 point. « Par tranche de 10 mots » est lu comme une tranche entamée.
    """
    bas, haut = round(cible * (1 - tolerance)), round(cible * (1 + tolerance))
    ecart = bas - mots if mots < bas else mots - haut if mots > haut else 0
    return -(-ecart // pas) if ecart > 0 else 0


def penalite_orthographe(fautes: int, par: int = 3, plafond: int = 4) -> int:
    """1 point toutes les `par` fautes, au plus `plafond` (rapport BCE 2025, synthèse)."""
    return min(plafond, max(0, fautes) // par)
