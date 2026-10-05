"""Aération des phrases denses. Aucun réseau, aucune écriture R2."""

from __future__ import annotations

import pytest

from bellecopie.conversion.aeration import (
    CLES_PROTEGEES,
    CleProtegeeError,
    aerer,
    compter_notations,
    meme_contenu,
    refuser_cle,
    titres,
)

_PHRASE = "On calcule $a = 1$ puis $b = 2$ donc $c = 3$."


def test_deux_notations_separent_la_phrase_sans_la_couper():
    source = f"Avant. {_PHRASE} Ensuite rien."
    resultat = aerer(source)
    assert resultat == f"Avant.\n\n{_PHRASE}\n\nEnsuite rien."
    assert resultat.count(_PHRASE) == 1
    assert "\n\n$b" not in resultat


def test_phrase_enrobee_redevient_une_seule_ligne():
    source = "On calcule $a = 1$ puis\n$b = 2$ donc $c = 3$."
    assert aerer(source) == _PHRASE


def test_une_seule_notation_ne_change_rien():
    source = "La sphère $S$ est compacte\nen dimension finie."
    assert aerer(source) == source


def test_paragraphe_deja_isole_est_idempotent():
    source = f"Intro.\n\n{_PHRASE}\n\nSuite $x$ seulement.\n"
    assert aerer(source) == source
    assert aerer(aerer(source)) == source


def test_parentheses_et_crochets_comptent():
    source = "Rayon \\(r\\), vitesse \\(v\\). Puis la force."
    assert compter_notations(source.split(".")[0] + ".") == 2
    assert aerer(source) == "Rayon \\(r\\), vitesse \\(v\\).\n\nPuis la force."


def test_titres_inchanges():
    source = (
        f"# Titre\n\n## Partie\n\n### Question 1\n\nAvant. {_PHRASE}\n\n#### Sous-question (a)\n"
    )
    resultat = aerer(source)
    assert titres(resultat) == ["# Titre", "## Partie", "### Question 1", "#### Sous-question (a)"]
    assert f"### Question 1\n\nAvant.\n\n{_PHRASE}\n\n#### Sous-question (a)\n" in resultat


def test_cloture_tableau_et_formule_affichee():
    source = (
        "```\n$a$\n\n$b$\n```\n\n"
        "| a | $b$ | $c$ |\n|---|---|---|\n| 1 | 2 | 3 |\n\n"
        "Force :\n\\[\nx = 1\n\\]\n\n"
        "Suite.\n"
    )
    assert aerer(source) == source


def test_dollars_doubles_et_saut_latex_ne_coupent_pas():
    source = "Donc\n$$x = 1$$ et $$y = 2$$.\n\nSuite \\[1mm] hors formule $z$.\n"
    # Deux blocs $$ : phrase dense, déjà seule dans son paragraphe après « Donc ».
    resultat = aerer(source)
    assert "$$x = 1$$ et $$y = 2$$." in resultat
    assert "\\[1mm]" in resultat
    assert meme_contenu(source, resultat)


def test_environnement_aligne_intact():
    source = "On compare.\n\\begin{align}\na &= b \\\\\n&= c\n\\end{align}\nSuite.\n"
    assert aerer(source) == source


def test_ne_separe_pas_une_abreviation():
    source = "Voir M. Dupont et cf. Le rapport $a$ et $b$ reste ici."
    # « M. » et « cf. » ne coupent pas : une seule phrase, déjà une ligne.
    assert aerer(source) == source


def test_tableau_texte_ne_devient_pas_une_seule_ligne():
    source = (
        "Diversité Forte\n"
        "Taille vaisseaux de 200 $\\mu$ m\n"
        "contre 20 $\\mu$ m dans le bois\n"
        "Rayons visibles\n"
    )
    resultat = aerer(source)
    assert "Diversité Forte Taille" not in resultat
    assert "Rayons visibles" in resultat.splitlines()
    assert meme_contenu(source, resultat)


def test_renvoi_numerote_reste_idempotent():
    source = "observé au document\n1. le bois $a$ et $b$ suivent.\n"
    une_fois = aerer(source)
    assert aerer(une_fois) == une_fois
    assert "\n\n1." not in une_fois


def test_liste_ne_fusionne_pas_deux_items():
    source = "- On a $a$ et $b$.\n- Suite simple.\n"
    resultat = aerer(source)
    assert resultat == "- On a $a$ et $b$.\n\n- Suite simple.\n"


def test_cle_protegee():
    cle = "copies/x-ens/mp/maths-a/2022/sonnet-programme.md"
    assert cle in CLES_PROTEGEES
    with pytest.raises(CleProtegeeError):
        refuser_cle(cle)


def test_deuxieme_passage_stable_apres_decoupe():
    source = f"Avant. {_PHRASE} Ensuite rien."
    une_fois = aerer(source)
    assert aerer(une_fois) == une_fois
    assert meme_contenu(source, une_fois)
