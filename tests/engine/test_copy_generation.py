"""Le refactor web-callable : generate_copy() produit en mémoire, sans I/O disque.

C'est l'invariant dont dépend le SaaS (web/worker) : appeler la génération sans écrire
dans data/generated/. produce_copy() (CLI) reste la couche de persistance, testée
ailleurs. On vérifie aussi la distinction à deux termes : corrigé (rapport du jury injecté)
vs copie IA.
"""

from __future__ import annotations

from pathlib import Path

import pytest

import bellecopie.generation.copy as mod
from bellecopie.generation import ExamContext, GeneratedCopy, generate_copy
from bellecopie.llm import Document, GenerationResult


class _FakeProvider:
    name = "opus"
    model = "claude-opus-4-8"

    def generate(self, system, instructions, documents, max_tokens=64000, effort="high"):
        texte = (
            "<analyse_du_rapport>\n| 1 | ok |\n</analyse_du_rapport>\n"
            "<copie>\n## Question 1\nRéponse.\n</copie>"
        )
        return GenerationResult(texte, {"modele": {"provider": "opus", "model": self.model}})


def _epreuve(rapport: Path | None = None) -> ExamContext:
    return ExamContext(
        concours="X-ENS",
        filiere="MP",
        matiere="Maths A",
        annee=2022,
        sujet=Path("/inexistant/sujet.pdf"),  # jamais lu : le provider est simulé
        rapport=rapport,
    )


def test_generate_copy_parse_les_balises(monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    res = generate_copy(_epreuve(), provider_name="opus")
    assert isinstance(res, GeneratedCopy)
    assert res.copie.strip().startswith("## Question 1")
    assert res.analyse is not None and "| 1 |" in res.analyse
    assert res.meta["modele"]["provider"] == "opus"


def test_generate_copy_n_ecrit_rien(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    # Cœur pur : ni le dossier de sortie, ni le répertoire courant ne reçoivent de fichier.
    sortie = tmp_path / "copies"
    sortie.mkdir()
    courant = tmp_path / "courant"
    courant.mkdir()
    monkeypatch.setattr(mod.config, "COPIES_DIR", sortie)
    monkeypatch.chdir(courant)
    generate_copy(_epreuve(), provider_name="opus")
    assert list(sortie.iterdir()) == []
    assert list(courant.iterdir()) == []


def test_copie_ia_sans_rapport(monkeypatch):
    """Sans document rapport_jury : c'est une copie IA, pas un corrigé."""
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    docs = [Document("sujet", "Sujet", Path("/x/sujet.pdf"))]
    res = generate_copy(_epreuve(), provider_name="opus", documents=docs)
    assert res.est_corrige is False


def test_corrige_avec_rapport_jury(monkeypatch):
    """Avec un document rapport_jury injecté : la copie est un corrigé."""
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    docs = [
        Document("sujet", "Sujet", Path("/x/sujet.pdf")),
        Document("rapport_jury", "Rapport du jury", Path("/x/rapport.pdf")),
    ]
    res = generate_copy(_epreuve(), provider_name="opus", documents=docs)
    assert res.est_corrige is True


class _SortieFournie(_FakeProvider):
    def __init__(self, texte: str):
        self.texte = texte

    def generate(self, system, instructions, documents, max_tokens=64000, effort="high"):
        return GenerationResult(self.texte, {"modele": {"provider": "opus", "model": self.model}})


ANALYSE = "<analyse_du_rapport>\n| 1 | attente du jury |\n</analyse_du_rapport>\n"


@pytest.mark.parametrize(
    "texte, attendu",
    [
        # Sortie tronquée : la balise <copie> s'ouvre mais ne se ferme jamais.
        (ANALYSE + "<copie>\n## Question 1\nRéponse coupée", "## Question 1\nRéponse coupée"),
        # Modèle qui oublie la balise <copie> : le texte reste, l'analyse non.
        (ANALYSE + "## Question 1\nRéponse.", "## Question 1\nRéponse."),
        # Analyse elle-même tronquée, sans copie : rien de l'audit n'est publié.
        ("## Question 1\nRéponse.\n<analyse_du_rapport>\n| 1 | coupé", "## Question 1\nRéponse."),
        # Ni balise ni analyse : la sortie brute est la copie.
        ("## Question 1\nRéponse.", "## Question 1\nRéponse."),
    ],
)
def test_copie_publiee_ne_contient_jamais_l_analyse(monkeypatch, texte, attendu):
    monkeypatch.setattr(mod, "get_provider", lambda name: _SortieFournie(texte))
    res = generate_copy(_epreuve(), provider_name="opus")
    assert res.copie == attendu
    assert "analyse_du_rapport" not in res.copie
    assert "attente du jury" not in res.copie
