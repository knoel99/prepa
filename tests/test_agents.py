"""Les sous-agents Claude Code restent synchronisés avec les fiches neutres `agents/`."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent


def _module():
    spec = importlib.util.spec_from_file_location(
        "generer_agents", RACINE / "scripts" / "generer_agents.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_fichiers_claude_a_jour():
    gen = _module()
    attendus = gen.attendus()
    assert attendus, "aucune fiche dans agents/"
    for chemin, contenu in attendus.items():
        assert chemin.exists(), f"{chemin.name} absent : lancer scripts/generer_agents.py"
        assert chemin.read_text(encoding="utf-8") == contenu, (
            f"{chemin.name} périmé : lancer scripts/generer_agents.py"
        )


def test_traduction_palier_et_outils(tmp_path):
    gen = _module()
    fiche = tmp_path / "essai.md"
    fiche.write_text(
        "---\nnom: essai\ndescription: Essai.\noutils: lecture, web\n"
        "palier: small\neffort: low\n---\n\nConsigne.\n",
        encoding="utf-8",
    )
    rendu = gen.rendre_claude(*gen.lire_fiche(fiche))
    assert "model: haiku\n" in rendu
    assert "tools: Read, Grep, Glob, WebFetch, WebSearch\n" in rendu
    assert rendu.endswith("Consigne.\n")


@pytest.mark.parametrize(
    "ligne, message",
    [("palier: geant", "palier inconnu"), ("effort: extreme", "effort inconnu")],
)
def test_fiche_invalide(tmp_path, ligne, message):
    gen = _module()
    cle = ligne.split(":")[0]
    valeurs = {"palier": "palier: small", "effort": "effort: low"}
    valeurs[cle] = ligne
    fiche = tmp_path / "essai.md"
    fiche.write_text(
        "---\nnom: essai\ndescription: Essai.\noutils: lecture\n"
        f"{valeurs['palier']}\n{valeurs['effort']}\n---\n\nConsigne.\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match=message):
        gen.lire_fiche(fiche)
