"""Le refactor web-callable : generer_corrige() produit en mémoire, sans I/O disque.

C'est l'invariant dont dépend le SaaS (web/worker) : appeler la génération sans écrire
dans data/generated/. corriger() (CLI) reste la couche de persistance, testée ailleurs.
"""

from __future__ import annotations

from pathlib import Path

import prepa.generation.corrige as mod
from prepa.generation import Epreuve, generer_corrige
from prepa.llm import GenerationResult


class _FakeProvider:
    name = "opus"
    model = "claude-opus-4-8"

    def generate(self, system, instructions, documents, max_tokens=64000, effort="high"):
        texte = (
            "<analyse_du_rapport>\n| 1 | ok |\n</analyse_du_rapport>\n"
            "<corrige>\n## Question 1\nRéponse.\n</corrige>"
        )
        return GenerationResult(texte, {"modele": {"provider": "opus", "model": self.model}})


def _epreuve() -> Epreuve:
    return Epreuve(
        concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022,
        sujet=Path("/inexistant/sujet.pdf"),  # jamais lu : le provider est simulé
    )


def test_generer_corrige_parse_les_balises(monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    res = generer_corrige(_epreuve(), provider_name="opus")
    assert res.corrige.strip().startswith("## Question 1")
    assert res.analyse is not None and "| 1 |" in res.analyse
    assert res.meta["modele"]["provider"] == "opus"


def test_generer_corrige_n_ecrit_rien(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    # Redirige le dossier de sortie du moteur vers un tmp vide et vérifie qu'il le reste.
    monkeypatch.setattr(mod.config, "CORRIGES_DIR", tmp_path)
    generer_corrige(_epreuve(), provider_name="opus")
    assert list(tmp_path.iterdir()) == []
