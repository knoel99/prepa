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
    "pred, gold, tol, ok",
    [
        (r"\sqrt{6}", r"\sqrt{6}", 1e-6, True),
        # sqrt(6) = 2.4494897… : l'arrondi à 6 décimales passe à 1e-3, pas à 1e-9.
        ("2.449489", r"\sqrt{6}", 1e-3, True),
        ("2.449489", r"\sqrt{6}", 1e-9, False),
        ("1", "1", 1e-6, True),
        (r"\frac{1}{2}", "0.5", 1e-6, True),
        ("5050", "5050", 1e-6, True),
        ("23", "24", 1e-6, False),
    ],
)
def test_numeric(pred, gold, tol, ok):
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


# --- Variante rédactionnelle -----------------------------------------------------------------


def test_compter_mots_conventions():
    assert grader.compter_mots("Peut-être que l'homme sauve 3 images.") == 7
    # Les noms d'auteurs du corpus comptent pour un mot, prénom compris ou non.
    auteurs = ("George Sand", "Marielle Macé", "Sand", "Macé")
    assert grader.compter_mots("George Sand répond à Marielle Macé et à Sand.", auteurs) == 7


def test_compter_mots_ignore_le_balisage_du_corrige():
    copie = (
        "# HEC ECG — Synthèse de textes 2025 · Corrigé brut\n\n"
        "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*\n\n"
        "**Problématique** : la nature en crise ?\n\n"
        "Un deux trois.\n\n* * *\n\nQuatre cinq.\n\n*(9 mots)*\n"
    )
    # Synthèse : la question initiale compte, pas son libellé (4 + 3 + 2, rapport BCE 2025).
    assert grader.compter_mots(copie) == 9
    assert grader.compter_mots(copie, gabarit="dissertation") == 9
    # Résumé : pas de question initiale, la ligne entière est hors décompte (3 + 2).
    assert grader.compter_mots(copie, resume=True) == 5


def test_compter_mots_resume_titre_et_reperes():
    copie = (
        "# ECRICOME ECG — Résumé de texte 2026 · Corrigé brut\n\n"
        "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*\n\n"
        "**Problématique** : le mur ?\n\n"
        "**Le mur, de l'enclos à l'œuvre**\n\n"
        "Un deux // trois quatre // (50) cinq (100) six.\n\n"
        "En 1782 (1872) il **peignit** le mur (3).\n\n*(14 mots)*\n"
    )
    # Titre en gras (1re ligne du corps) et repères hors décompte ; la date, le nombre (3)
    # et le gras dans le texte comptent : 6 + 8.
    assert grader.compter_mots(copie, resume=True) == 14
    # Synthèse : le titre et la question initiale comptent, les repères non (2 + 8 + 14).
    assert grader.compter_mots(copie) == 24
    # Hors gabarit synthèse, les repères ne sont pas retirés : « (50) », « (100) » comptent.
    assert grader.compter_mots(copie, gabarit="dissertation") == 26
    # Un paragraphe en gras qui n'est pas la première ligne du corps compte.
    assert grader.compter_mots("Un.\n\n**Deux trois.**\n", resume=True) == 3
    # Apostrophe qui coupe, trait d'union qui ne coupe pas, comme le jury.
    assert grader.compter_mots("L'aujourd'hui // peut-être") == 4


@pytest.mark.parametrize(
    ("mots", "points"),
    [(300, 0), (270, 0), (330, 0), (331, 1), (340, 1), (341, 2), (269, 1), (260, 1), (259, 2)],
)
def test_penalite_longueur_bce(mots, points):
    assert grader.penalite_longueur(mots) == points


def test_penalite_orthographe_bce():
    assert [grader.penalite_orthographe(n) for n in (0, 2, 3, 5, 6, 12, 30)] == [
        0,
        0,
        1,
        1,
        2,
        4,
        4,
    ]


def test_expr_refuse_le_code_injecte(tmp_path):
    """parse_expr fait un eval : une réponse de modèle ne doit jamais exécuter de code."""
    temoin = tmp_path / "pwned"
    charge = f"__import__('os').system('touch {temoin}')"
    for type_ in ("expr", "numeric"):
        assert grader.corriger_reponse(type_, charge, "1").correct is False
    # Même sans `_` ni guillemet : eval(chr(95)+…) rebâtit la charge en lettres et chiffres.
    en_lettres = "eval(" + "+".join(f"chr({ord(c)})" for c in charge.replace("'", '"')) + ")"
    for type_ in ("expr", "numeric"):
        grader.corriger_reponse(type_, en_lettres, "1")
        grader.corriger_reponse(type_, "exec(chr(49))", "1")
    assert not temoin.exists()
    assert grader.corriger_reponse("expr", r"\frac{1}{2}x", "x/2").correct is True
    assert grader.corriger_reponse("expr", r"\sqrt{2}\sin(x)", "sqrt(2)*sin(x)").correct is True
    assert grader.corriger_reponse("numeric", r"\pi", "3.14159", 1e-3).correct is True
    assert grader.corriger_reponse("numeric", "2π − 1", "5.2832", 1e-3).correct is True
    assert grader.corriger_reponse("expr", "x\n+ 1", "1 + x").correct is True
