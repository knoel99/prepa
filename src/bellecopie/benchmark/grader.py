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
"""

from __future__ import annotations

import re
from dataclasses import dataclass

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
        .replace("^", "**")
        .replace("{", "(")
        .replace("}", ")")
    )
    return s.strip()


def _sympifier(s: str):
    """Parse une chaîne (éventuellement LaTeX) en expression sympy, ou lève."""
    return parse_expr(_latex_vers_sympy(s), transformations=_TRANSFOS, evaluate=True)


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
