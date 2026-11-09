"""Contenu publié sans marque : nettoyage des données et garde-fou des gabarits."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from bellecopie.export.sans_marque import contient_marque, main, retirer_marque
from bellecopie.prompts import copy as prompts_copy

RACINE = Path(__file__).resolve().parents[2]

# Gabarits et prompts dont sortent les copies et les corrigés publiés.
SOURCES_DE_CONTENU = [
    RACINE / "src/bellecopie/export/ressources/corrige.latex",
    RACINE / "src/bellecopie/export/ressources/corrige.lua",
    RACINE / "src/bellecopie/export/corriges_latex.py",
    *sorted((RACINE / "src/bellecopie/prompts").glob("*.py")),
    RACINE / "docs/CORRIGES.md",
    *sorted((RACINE / "docs/prompts").glob("*.md")),
]

_MARQUES = re.compile(
    r"belle\s+copie|labellecopie|sujet-corriges\.ai|sujets\s+et\s+corrigés\.ai", re.I
)


@pytest.mark.parametrize("chemin", SOURCES_DE_CONTENU, ids=lambda p: p.name)
def test_aucune_marque_dans_les_gabarits_et_prompts(chemin):
    texte = chemin.read_text(encoding="utf-8")
    assert not _MARQUES.search(texte), f"marque ou nom de site dans {chemin}"


def test_preambule_et_consigne_auteur_neutres():
    assert not _MARQUES.search(prompts_copy.PREAMBULE_LATEX)
    source = (RACINE / "src/bellecopie/prompts/copy.py").read_text(encoding="utf-8")
    assert "\\author{Copie rédigée par IA}" in source


def test_gabarit_sans_nom_d_outil_interne():
    # Le .tex publié recopie le gabarit : ni nom de paquet, ni commande interne.
    gabarit = (RACINE / "src/bellecopie/export/ressources/corrige.latex").read_text()
    assert not re.search(r"bellecopie|exporter-corriges|data/generated", gabarit)


def test_gabarit_pdf_sans_marque_ni_url():
    gabarit = (RACINE / "src/bellecopie/export/ressources/corrige.latex").read_text()
    assert "pdfauthor={Rédigé par IA}" in gabarit
    assert "$url$" not in gabarit
    assert "Corrigé rédigé par IA, non officiel" in gabarit


@pytest.mark.parametrize(
    ("avant", "apres"),
    [
        (
            "*Corrigé rédigé par IA (La Belle Copie), non officiel. Signalez toute erreur.*",
            "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*",
        ),
        ("\\author{Copie IA --- La Belle Copie}", "\\author{Copie IA}"),
        ("\\author{Copie IA --- \\textit{La Belle Copie}}", "\\author{Copie IA}"),
        (
            "\\author{Copie rédigée par une IA --- \\emph{La Belle Copie}}",
            "\\author{Copie rédigée par une IA}",
        ),
        ("\\author{La Belle Copie --- copie IA}", "\\author{Copie IA}"),
        (
            "\\author{La Belle Copie — copie rédigée par une IA}",
            "\\author{Copie rédigée par une IA}",
        ),
        (
            "\\author{\\textit{La Belle Copie} --- copie rédigée et commentée}",
            "\\author{Copie rédigée et commentée}",
        ),
        ("La Belle Copie — copie IA", "Copie IA"),
        (
            "*Relecture de `c.tex` (corrigé rédigé par IA, La Belle Copie).*",
            "*Relecture de `c.tex` (corrigé rédigé par IA).*",
        ),
        (
            "*Relecture de `c.tex` par IA (La Belle Copie), non officielle.*",
            "*Relecture de `c.tex` par IA, non officielle.*",
        ),
        ("Voir https://labellecopie.fr/epreuves/x.", "Voir."),
    ],
)
def test_retirer_marque(avant, apres):
    assert retirer_marque(avant) == apres
    assert not contient_marque(retirer_marque(avant))
    # Idempotente.
    assert retirer_marque(apres) == apres


def test_ne_touche_pas_au_reste():
    texte = "Une belle question. Isabelle s'imagina. $x$ --- fin."
    assert retirer_marque(texte) == texte
    assert not contient_marque(texte)


def test_cli_reecrit_et_verifie(tmp_path, capsys):
    f = tmp_path / "c.md"
    f.write_text(
        "# T\n\n*Corrigé rédigé par IA (La Belle Copie), non officiel.*\n", encoding="utf-8"
    )
    assert main(["--verifier", str(f)]) == 1
    assert main([str(f)]) == 0
    assert "Belle" not in f.read_text(encoding="utf-8")
    assert main(["--verifier", str(f)]) == 0
