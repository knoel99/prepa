"""Piège du `.gitignore` sur les branches de données (scripts/verifier_corriges.py,
scripts/ajouter_donnees.py) : un nouveau corrigé ignoré en silence doit être signalé, puis
ajouté par `git add -f`, sans jamais prendre `.construction/`."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[2]
SCRIPTS = RACINE / "scripts"

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git absent")


def _charger(nom: str):
    if str(SCRIPTS) not in sys.path:
        sys.path.insert(0, str(SCRIPTS))
    spec = importlib.util.spec_from_file_location(nom, SCRIPTS / f"{nom}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _git(depot: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=depot, check=True, capture_output=True, text=True
    ).stdout


def _ecrire(chemin: Path, texte: str = "x") -> Path:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")
    return chemin


@pytest.fixture
def depot(tmp_path):
    """Dépôt git minimal qui reproduit le bloc « Repli legacy » du `.gitignore`."""
    racine = tmp_path / "depot"
    racine.mkdir()
    _git(racine, "init", "-q", "-b", "master")
    _git(racine, "config", "user.email", "test@example.invalid")
    _git(racine, "config", "user.name", "Test")
    _ecrire(
        racine / ".gitignore",
        "/data/generated/corriges/*.md\n/data/generated/corriges/*.pdf\n"
        "/data/generated/corriges/*.json\n/data/sources/annales/**/*.pdf\n",
    )
    corriges = racine / "data" / "generated" / "corriges"
    suivi = _ecrire(corriges / "corrige-brut_ancien_mp_maths_2026.md", "v1")
    _git(racine, "add", ".gitignore")
    _git(racine, "add", "-f", str(suivi.relative_to(racine)))
    _git(racine, "commit", "-q", "-m", "init")
    return racine, corriges


def _nouveaux(corriges: Path) -> dict[str, Path]:
    slug = "neuf_tsi_anglais_2026"
    return {
        "brut": _ecrire(corriges / f"corrige-brut_{slug}.md"),
        "pdf": _ecrire(corriges / f"corrige-guide_{slug}.pdf"),
        "meta": _ecrire(corriges / f"corrige_{slug}.meta.json", "{}"),
        "revue": _ecrire(corriges / f"revue-programme_{slug}.md"),
        "bilan": _ecrire(corriges / "BILAN-CORRECTIONS-2026-11-12.md"),
        "construction": _ecrire(corriges / ".construction" / slug / "brouillon.md"),
    }


def test_hors_depot_git_pas_de_controle(tmp_path):
    vc = _charger("verifier_corriges")
    dossier = _ecrire(tmp_path / "corriges" / "corrige-brut_x_mp_maths_2026.md").parent
    assert vc.fichiers_ignores(dossier) is None
    assert vc.controle_git(dossier) == ([], [])


def test_liste_les_ignores_hors_construction(depot):
    racine, corriges = depot
    vc = _charger("verifier_corriges")
    f = _nouveaux(corriges)
    ignores = vc.fichiers_ignores(corriges)
    assert set(ignores) == {f["brut"], f["pdf"], f["meta"], f["revue"], f["bilan"]}
    assert f["construction"] not in ignores  # .construction/ n'est jamais signalé


def test_erreur_sur_branche_donnees(depot):
    racine, corriges = depot
    vc = _charger("verifier_corriges")
    _nouveaux(corriges)
    _git(racine, "checkout", "-q", "-b", "donnees/essai")
    erreurs, alertes = vc.controle_git(corriges)
    assert len(erreurs) == 1 and not alertes
    assert "donnees/essai" in erreurs[0]
    assert "git add -f" in erreurs[0] and "make donnees-add" in erreurs[0]
    assert "data/generated/corriges/corrige-brut_neuf_tsi_anglais_2026.md" in erreurs[0]


def test_avertissement_hors_branche_donnees(depot):
    _, corriges = depot
    vc = _charger("verifier_corriges")
    _nouveaux(corriges)
    erreurs, alertes = vc.controle_git(corriges)
    assert not erreurs and len(alertes) == 1


def test_rien_a_signaler_quand_tout_est_suivi(depot):
    racine, corriges = depot
    vc = _charger("verifier_corriges")
    _git(racine, "checkout", "-q", "-b", "donnees/essai")
    assert vc.controle_git(corriges) == ([], [])


def test_main_sort_en_erreur_sur_branche_donnees(depot, monkeypatch, capsys):
    racine, corriges = depot
    vc = _charger("verifier_corriges")
    _nouveaux(corriges)
    _git(racine, "checkout", "-q", "-b", "donnees/essai")
    monkeypatch.setattr(vc, "DOSSIER", corriges)
    monkeypatch.setattr(vc, "verifier", lambda slug: ([], []))
    assert vc.main(["ancien_mp_maths_2026"]) == 1
    assert "[KO] git" in capsys.readouterr().out


def test_ajouter_donnees(depot):
    racine, corriges = depot
    ad = _charger("ajouter_donnees")
    f = _nouveaux(corriges)
    slug = "neuf_tsi_anglais_2026"
    figure = _ecrire(corriges / "figures" / slug / "q1-schema.svg", "<svg/>")
    aux = _ecrire(corriges / f"corrige-brut_{slug}.aux")  # sous-produit LaTeX, non ignoré
    annales = racine / "data" / "sources" / "annales"
    sujet = _ecrire(annales / slug / "sujet.pdf")
    autre = _ecrire(annales / "sans_rapport_mp_maths_2026" / "sujet.pdf")
    # Fichier suivi puis modifié : repris aussi.
    ancien = corriges / "corrige-brut_ancien_mp_maths_2026.md"
    ancien.write_text("v2", encoding="utf-8")

    fichiers = set(ad.fichiers_a_ajouter(corriges, annales))
    attendus = {f["brut"], f["pdf"], f["meta"], f["revue"], f["bilan"], figure, sujet, ancien}
    assert fichiers == attendus
    assert f["construction"] not in fichiers and aux not in fichiers and autre not in fichiers

    # Restreint à un slug : ni le BILAN (sans slug) ni l'autre épreuve.
    seuls = set(ad.fichiers_a_ajouter(corriges, annales, {slug}))
    assert seuls == {f["brut"], f["pdf"], f["meta"], f["revue"], figure, sujet}

    _git(racine, "add", "-f", "--", *[str(p.relative_to(racine)) for p in fichiers])
    indexes = set(_git(racine, "diff", "--cached", "--name-only").split())
    assert "data/generated/corriges/corrige-brut_neuf_tsi_anglais_2026.md" in indexes
    assert not any(".construction" in p for p in indexes)


def test_slug_de(tmp_path):
    ad = _charger("ajouter_donnees")
    d = tmp_path
    assert ad.slug_de(d / "corrige_ats_ats_anglais_2026.meta.json", d) == "ats_ats_anglais_2026"
    assert ad.slug_de(d / "revue-jury_x_mp_maths_2026.md", d) == "x_mp_maths_2026"
    assert ad.slug_de(d / "figures" / "a_b_c_2026" / "q1.svg", d) == "a_b_c_2026"
    assert ad.slug_de(d / "BILAN-LOT-01.md", d) is None
