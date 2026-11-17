"""Publication ciblée : trois sources, douze extraits, aucune autre clé R2."""

from __future__ import annotations

import importlib.util
import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/preparer_rapports_communs.py"
spec = importlib.util.spec_from_file_location("preparer_rapports_communs", SCRIPT)
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)

ATTENDUES = {
    f"annales/insp/externe/{matiere}/{annee}/rapport.pdf"
    for matiere in (
        "question-contemporaine",
        "economie",
        "droit-public",
        "questions-a-reponses-courtes",
        "cas-pratique",
    )
    for annee in (2025, 2026)
} | {
    "annales/agregation/maths/mathematiques-generales/2025/rapport.pdf",
    "annales/agregation/maths/analyse-et-probabilites/2025/rapport.pdf",
}


def _pdf(chemin, nb_pages):
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open() as document:
        for numero in range(1, nb_pages + 1):
            document.new_page().insert_text((50, 50), f"Page source {numero}")
        document.save(chemin)


@pytest.fixture
def extraits(monkeypatch, tmp_path):
    appels = []
    comptes = iter([143, 163, 160])

    def faux_telechargement(url, chemin):
        appels.append(url)
        _pdf(chemin, next(comptes))

    monkeypatch.setattr(publication, "telecharger", faux_telechargement)
    destination = tmp_path / "annales"
    publication.preparer(destination)
    return destination, appels


def test_extraction_des_douze_seuls_rapports(extraits):
    pymupdf = pytest.importorskip("pymupdf")
    destination, appels = extraits
    fichiers = list(destination.rglob("*.*"))
    assert len(appels) == len(set(appels)) == 3
    assert (
        {"annales/" + p.relative_to(destination).as_posix() for p in fichiers}
        == publication.cles_attendues()
        == ATTENDUES
    )
    for _, table, _ in publication.SOURCES:
        for sg, plages in table.items():
            debut, fin = plages[0]
            with pymupdf.open(destination.joinpath(*sg.split("_"), "rapport.pdf")) as extrait:
                assert extrait.page_count == fin - debut + 2
                assert extrait[0].get_text() == "Page source 1\n"
                assert f"Page source {debut}\n" == extrait[1].get_text()
                assert f"Page source {fin}\n" == extrait[-1].get_text()
    assert not (destination.parent / "copies").exists()
    assert not (destination.parent / "corriges").exists()
    assert not (destination.parent / "programmes").exists()


def test_plan_django_miroir_exactement_douze_cles_hierarchiques(extraits, tmp_path):
    pytest.importorskip("django")
    destination, _ = extraits
    racine = SCRIPT.parent.parent
    environnement = os.environ | {
        "DJANGO_DEBUG": "true",
        "DATABASE_URL": "",
        "PYTHONPATH": str(racine / "src"),
    }
    resultat = subprocess.run(
        [
            sys.executable,
            "manage.py",
            "sync_docs_to_r2",
            "--dir",
            str(destination),
            "--prefix",
            "annales",
            "--dry-run",
        ],
        cwd=racine / "apps/api",
        env=environnement,
        capture_output=True,
        text=True,
        check=True,
    )
    lignes = resultat.stdout.splitlines()
    assert lignes[0] == "dry-run : 12 fichier(s), 0 ignoré(s)."
    assert len(lignes[1:]) == 12
    assert set(lignes[1:]) == ATTENDUES
    chemin = tmp_path / "plan-django.txt"
    chemin.write_text(resultat.stdout)
    publication.verifier_plan(chemin)


def test_source_incomplete_ne_produit_aucun_extrait(monkeypatch, tmp_path):
    monkeypatch.setattr(publication, "telecharger", lambda _, p: _pdf(p, 10))
    destination = tmp_path / "annales"
    with pytest.raises(ValueError, match="PDF complet inattendu"):
        publication.preparer(destination)
    assert not destination.exists()


def test_dossier_non_vide_refuse_avant_telechargement(monkeypatch, tmp_path):
    def interdit(*_):
        pytest.fail("Aucun téléchargement ne doit commencer")

    monkeypatch.setattr(publication, "telecharger", interdit)
    (tmp_path / "sujet.pdf").write_bytes(b"original")
    with pytest.raises(ValueError, match="doit être vide"):
        publication.preparer(tmp_path)
    assert (tmp_path / "sujet.pdf").read_bytes() == b"original"


class Reponse(io.BytesIO):
    def geturl(self):
        return "https://www.insp.gouv.fr/rapport.pdf"


def test_html_200_refuse(monkeypatch, tmp_path):
    monkeypatch.setattr(
        publication, "urlopen", lambda *_args, **_kwargs: Reponse(b"<html>erreur</html>")
    )
    with pytest.raises(ValueError, match="en-tête PDF"):
        publication.telecharger("https://www.insp.gouv.fr/rapport.pdf", tmp_path / "source.pdf")
    assert not (tmp_path / "source.pdf").exists()


def test_source_non_officielle_refusee(tmp_path):
    with pytest.raises(ValueError, match="sites officiels"):
        publication.telecharger("https://exemple.fr/rapport.pdf", tmp_path / "source.pdf")


@pytest.mark.parametrize("avec_chemin", [False, True])
def test_plan_exact_accepte(tmp_path, avec_chemin):
    chemin = tmp_path / "plan.txt"
    lignes = [
        f"{cle}\t/tmp/{i}.pdf" if avec_chemin else cle for i, cle in enumerate(sorted(ATTENDUES))
    ]
    chemin.write_text("dry-run : 12 fichier(s), 0 ignoré(s).\n" + "\n".join(lignes) + "\n")
    publication.verifier_plan(chemin)


@pytest.mark.parametrize(
    "defaut", ["sujet", "autre-famille", "doublon", "manquant", "ignore", "cle-plate"]
)
def test_plan_hors_perimetre_refuse(tmp_path, defaut):
    cles = sorted(publication.cles_attendues())
    entete = "dry-run : 12 fichier(s), 0 ignoré(s)."
    if defaut == "sujet":
        cles[0] = cles[0].replace("rapport.pdf", "sujet.pdf")
    elif defaut == "autre-famille":
        cles[0] = "corriges/insp_externe_economie_2026/brut.md"
    elif defaut == "doublon":
        cles[0] = cles[1]
    elif defaut == "manquant":
        cles.pop()
    elif defaut == "cle-plate":
        cles[0] = "annales/agregation_maths_analyse-et-probabilites_2025/rapport.pdf"
    else:
        entete = "dry-run : 12 fichier(s), 1 ignoré(s)."
    chemin = tmp_path / "plan.txt"
    chemin.write_text(entete + "\n" + "\n".join(cles) + "\n")
    with pytest.raises(ValueError):
        publication.verifier_plan(chemin)
