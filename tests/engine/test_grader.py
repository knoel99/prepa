"""Tests du grader déterministe — fonctions pures, aucun appel API.

Ces tests prouvent le point central du mode capacité : la correction est reproductible et
ne dépend d'aucun juge-LLM. Ils tournent hors-ligne (`pytest tests/test_grader.py`).
"""

from __future__ import annotations

import pytest

from bellecopie.benchmark import grader


# --- Extraction de la réponse finale -------------------------------------------------------


@pytest.mark.parametrize(
    "texte, attendu",
    [
        (r"Donc la limite vaut \boxed{\sqrt{6}}.", r"\sqrt{6}"),
        (r"calcul... \boxed{1} puis on recommence \boxed{42}", "42"),  # dernier boxed
        (
            r"\boxed{\frac{a}{b} + \frac{c}{d}}",
            r"\frac{a}{b} + \frac{c}{d}",
        ),  # accolades imbriquées
        ("Après réflexion.\nRéponse : 24", "24"),  # marqueur textuel
        ("RÉPONSE FINALE = B", "B"),
        ("je ne conclus pas dans le bon format", None),  # rien d'exploitable
        ("", None),
    ],
)
def test_extraire_reponse(texte, attendu):
    assert grader.extraire_reponse(texte) == attendu


# --- numeric -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "pred, gold, ok",
    [
        (r"\sqrt{6}", r"\sqrt{6}", True),
        ("2.449489", r"\sqrt{6}", True),  # ~sqrt(6) dans la tolérance par défaut ? non (1e-6)
        ("1", "1", True),
        (r"\frac{1}{2}", "0.5", True),
        ("5050", "5050", True),
        ("23", "24", False),
    ],
)
def test_numeric(pred, gold, ok):
    # tolérance large pour l'approx décimale volontaire de sqrt(6).
    tol = 1e-3 if pred.startswith("2.449") else 1e-6
    assert grader.corriger_reponse("numeric", pred, gold, tol).correct is ok


def test_numeric_tolerance_stricte_rejette_approximation_grossiere():
    assert grader.corriger_reponse("numeric", "2.449", r"\sqrt{6}", 1e-6).correct is False


def test_numeric_tolerance_est_absolue_pas_relative():
    """tolérance=0.5 doit rester un écart absolu : 5000 ≠ 5050 (et non ±50 %)."""
    assert grader.corriger_reponse("numeric", "5000", "5050", 0.5).correct is False
    assert grader.corriger_reponse("numeric", "5050.4", "5050", 0.5).correct is True


def test_expr_fonctions_latex():
    """\\ln, \\sin… doivent parser (backslash retiré) pour l'équivalence symbolique."""
    assert grader.corriger_reponse("expr", r"2x\ln(x)+x", "2*x*log(x)+x").correct is True
    assert grader.corriger_reponse("expr", r"\sin(x)^2+\cos(x)^2", "1").correct is True


# --- expr (équivalence symbolique) ---------------------------------------------------------


@pytest.mark.parametrize(
    "pred, gold, ok",
    [
        ("2*x+1", "1+2*x", True),  # commutativité
        ("2*x*ln(x) + x", "x + 2*x*log(x)", True),  # ln == log en sympy
        ("(x-2)*(x-3)", "x^2 - 5*x + 6", True),  # forme factorisée vs développée
        ("cos(x)^2 + sin(x)^2", "1", True),  # identité trigonométrique
        ("x+1", "x+2", False),
    ],
)
def test_expr(pred, gold, ok):
    assert grader.corriger_reponse("expr", pred, gold).correct is ok


# --- exact / choix -------------------------------------------------------------------------


@pytest.mark.parametrize(
    "pred, gold, ok",
    [
        ("Oui", "oui", True),
        (r"$S_4$", "S_4", True),
        ("non", "oui", False),
    ],
)
def test_exact(pred, gold, ok):
    assert grader.corriger_reponse("exact", pred, gold).correct is ok


@pytest.mark.parametrize(
    "pred, gold, ok",
    [
        ("B", "B", True),
        ("la reponse est B)", "B", True),
        ("C", "B", False),
    ],
)
def test_choix(pred, gold, ok):
    assert grader.corriger_reponse("choix", pred, gold).correct is ok


# --- robustesse ----------------------------------------------------------------------------


def test_reponse_absente_compte_comme_fausse():
    c = grader.corriger_reponse("numeric", None, "1")
    assert c.correct is False and c.extrait is None


def test_corriger_copie_bout_en_bout():
    copie = r"On calcule l'aire... finalement \boxed{1}."
    assert grader.corriger_copie("numeric", copie, "1").correct is True


def test_type_inconnu_leve():
    with pytest.raises(ValueError):
        grader.corriger_reponse("inconnu", "1", "1")


def test_determinisme_repetable():
    """Même entrée → même verdict (aucune source d'aléa ni d'appel externe)."""
    args = ("expr", "(x-2)*(x-3)", "x^2-5*x+6")
    verdicts = {grader.corriger_reponse(*args).correct for _ in range(5)}
    assert verdicts == {True}
