"""Publication ciblée : trois sources, douze extraits, aucune autre clé R2."""

from __future__ import annotations

import importlib.util
import io
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/preparer_rapports_communs.py"
spec = importlib.util.spec_from_file_location("preparer_rapports_communs", SCRIPT)
publication = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publication)


def _pdf(chemin, nb_pages):
    pymupdf = pytest.importorskip("pymupdf")
    with pymupdf.open() as document:
        for numero in range(1, nb_pages + 1):
            document.new_page().insert_text((50, 50), f"Page source {numero}")
        document.save(chemin)


def test_extraction_des_douze_seuls_rapports(monkeypatch, tmp_path):
    pymupdf = pytest.importorskip("pymupdf")
    appels = []
    comptes = iter([143, 163, 160])

    def faux_telechargement(url, chemin):
        appels.append(url)
        _pdf(chemin, next(comptes))

    monkeypatch.setattr(publication, "telecharger", faux_telechargement)
    destination = tmp_path / "annales"
    publication.preparer(destination)
    fichiers = list(destination.rglob("*.*"))
    assert len(appels) == len(set(appels)) == 3
    assert {
        "annales/" + p.relative_to(destination).as_posix() for p in fichiers
    } == publication.cles_attendues()
    for _, table, _ in publication.SOURCES:
        for sg, plages in table.items():
            debut, fin = plages[0]
            with pymupdf.open(destination / sg / "rapport.pdf") as extrait:
                assert extrait.page_count == fin - debut + 2
                assert extrait[0].get_text() == "Page source 1\n"
                assert f"Page source {debut}\n" == extrait[1].get_text()
                assert f"Page source {fin}\n" == extrait[-1].get_text()
    assert not (tmp_path / "copies").exists()
    assert not (tmp_path / "corriges").exists()
    assert not (tmp_path / "programmes").exists()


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


def test_plan_exact_accepte(tmp_path):
    chemin = tmp_path / "plan.txt"
    lignes = [f"{cle}\t/tmp/{i}.pdf" for i, cle in enumerate(sorted(publication.cles_attendues()))]
    chemin.write_text("dry-run : 12 fichier(s), 0 ignoré(s).\n" + "\n".join(lignes) + "\n")
    publication.verifier_plan(chemin)


@pytest.mark.parametrize("defaut", ["sujet", "autre-famille", "doublon", "manquant", "ignore"])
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
    else:
        entete = "dry-run : 12 fichier(s), 1 ignoré(s)."
    chemin = tmp_path / "plan.txt"
    chemin.write_text(entete + "\n" + "\n".join(cles) + "\n")
    with pytest.raises(ValueError):
        publication.verifier_plan(chemin)
