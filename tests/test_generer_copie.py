"""Le refactor web-callable : generer_copie() produit en mémoire, sans I/O disque.

C'est l'invariant dont dépend le SaaS (web/worker) : appeler la génération sans écrire
dans data/generated/. produire_copie() (CLI) reste la couche de persistance, testée
ailleurs. On vérifie aussi la distinction à deux termes : corrigé (rapport du jury injecté)
vs copie IA.
"""

from __future__ import annotations

from pathlib import Path

import prepa.generation.copie as mod
from prepa.generation import CopieIA, Epreuve, generer_copie
from prepa.llm import Document, GenerationResult


class _FakeProvider:
    name = "opus"
    model = "claude-opus-4-8"

    def generate(self, system, instructions, documents, max_tokens=64000, effort="high"):
        texte = (
            "<analyse_du_rapport>\n| 1 | ok |\n</analyse_du_rapport>\n"
            "<copie>\n## Question 1\nRéponse.\n</copie>"
        )
        return GenerationResult(texte, {"modele": {"provider": "opus", "model": self.model}})


def _epreuve(rapport: Path | None = None) -> Epreuve:
    return Epreuve(
        concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022,
        sujet=Path("/inexistant/sujet.pdf"),  # jamais lu : le provider est simulé
        rapport=rapport,
    )


def test_generer_copie_parse_les_balises(monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    res = generer_copie(_epreuve(), provider_name="opus")
    assert isinstance(res, CopieIA)
    assert res.copie.strip().startswith("## Question 1")
    assert res.analyse is not None and "| 1 |" in res.analyse
    assert res.meta["modele"]["provider"] == "opus"


def test_generer_copie_n_ecrit_rien(tmp_path, monkeypatch):
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    # Redirige le dossier de sortie du moteur vers un tmp vide et vérifie qu'il le reste.
    monkeypatch.setattr(mod.config, "COPIES_DIR", tmp_path)
    generer_copie(_epreuve(), provider_name="opus")
    assert list(tmp_path.iterdir()) == []


def test_copie_ia_sans_rapport(monkeypatch):
    """Sans document rapport_jury : c'est une copie IA, pas un corrigé."""
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    docs = [Document("sujet", "Sujet", Path("/x/sujet.pdf"))]
    res = generer_copie(_epreuve(), provider_name="opus", documents=docs)
    assert res.est_corrige is False


def test_corrige_avec_rapport_jury(monkeypatch):
    """Avec un document rapport_jury injecté : la copie est un corrigé."""
    monkeypatch.setattr(mod, "get_provider", lambda name: _FakeProvider())
    docs = [
        Document("sujet", "Sujet", Path("/x/sujet.pdf")),
        Document("rapport_jury", "Rapport du jury", Path("/x/rapport.pdf")),
    ]
    res = generer_copie(_epreuve(), provider_name="opus", documents=docs)
    assert res.est_corrige is True
