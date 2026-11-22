"""Tests hors ligne du classement des réponses de scripts/collecter_manifeste.py."""

import hashlib
import importlib.util
import io
import sys
from pathlib import Path

import pytest

pypdf = pytest.importorskip("pypdf")

_SPEC = importlib.util.spec_from_file_location(
    "collecter_manifeste", Path(__file__).parents[1] / "scripts" / "collecter_manifeste.py"
)
cm = importlib.util.module_from_spec(_SPEC)
sys.modules["collecter_manifeste"] = cm
_SPEC.loader.exec_module(cm)


def _pdf(pages: int = 2) -> bytes:
    ecrivain = pypdf.PdfWriter()
    for _ in range(pages):
        ecrivain.add_blank_page(width=200, height=200)
    tampon = io.BytesIO()
    ecrivain.write(tampon)
    return tampon.getvalue()


def test_pdf_valide_trouve():
    res = cm.classer_reponse(200, "application/pdf", _pdf(3))
    assert res.statut == "trouve"
    assert res.pages == "3"
    assert len(res.sha256) == 64


@pytest.mark.parametrize("code", [401, 403, 429])
def test_refus_bloque(code):
    assert cm.classer_reponse(code, "text/html", b"<html>").statut == "bloque"


def test_defi_anti_robot_bloque_meme_en_200():
    corps = b"<html><title>Just a moment...</title><script src=/cdn-cgi/challenge-platform>"
    assert cm.classer_reponse(200, "text/html; charset=utf-8", corps).statut == "bloque"


def test_404_absent_et_html_douteux():
    assert cm.classer_reponse(404, "text/html", b"").statut == "absent"
    assert cm.classer_reponse(200, "text/html", b"<html>sujet</html>").statut == "douteux"


def test_pdf_corrompu_douteux():
    res = cm.classer_reponse(200, "application/pdf", b"%PDF-1.7 tronque")
    assert res.statut == "douteux"


def test_sha256_different_rend_douteux_et_garde_la_remarque():
    res = cm.classer_reponse(200, "application/pdf", _pdf())
    ligne = {"url": "u", "statut": "trouve_non_verifie", "sha256": "0" * 64, "remarque": "x"}
    nouvelle = cm.fusionner(ligne, res)
    assert nouvelle["statut"] == "douteux"
    assert nouvelle["remarque"].startswith("x ; script : sha256 différent")


def test_reserve_humaine_survit_a_un_pdf_lisible_et_ne_double_pas_la_mention():
    res = cm.classer_reponse(200, "application/pdf", _pdf())
    res.remarque = "vérifié sur fichier récupéré manuellement"
    ligne = {"statut": "incomplet", "sha256": res.sha256, "remarque": "manuel : pièce manquante"}
    nouvelle = cm.fusionner(ligne, res)
    assert nouvelle["statut"] == "incomplet"
    assert nouvelle["remarque"] == (
        "manuel : pièce manquante ; script : vérifié sur fichier récupéré manuellement"
    )
    encore = cm.fusionner(nouvelle, res)
    assert encore["remarque"] == nouvelle["remarque"]


def test_trouve_manuel_sans_fichier_repart_au_reseau_pas_les_autres():
    empreinte = "ab" * 32
    manuel = {
        "url": "https://www.education.gouv.fr/a.pdf",
        "statut": "trouve",
        "sha256": empreinte,
        "remarque": "manuel : ok",
    }
    ancienne = {**manuel, "remarque": "échantillon déjà ouvert"}
    assert cm.action(manuel, {}, False) == "reseau"
    assert cm.action(ancienne, {}, False) == "ignorer"
    assert cm.action(manuel, {empreinte: Path("a.pdf")}, False) == "local"
    assert cm.action(ancienne, {}, True) == "reseau"


def _reseau_interdit(*_args, **_kwargs):
    raise AssertionError("réseau")


def test_trouve_sha_local_est_accepte_sans_reseau(tmp_path, monkeypatch):
    pdf = _pdf(2)
    empreinte = hashlib.sha256(pdf).hexdigest()
    dossier = tmp_path / "pdfs"
    dossier.mkdir()
    (dossier / "sujet.pdf").write_bytes(pdf)
    manifeste = tmp_path / "lot.tsv"
    manifeste.write_text(
        "url\tstatut\tsha256\tremarque\n"
        f"https://www.education.gouv.fr/sujet.pdf\ttrouve\t{empreinte}\tmanuel : sujet\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(cm, "Collecteur", _reseau_interdit)

    code = cm.main(
        [
            str(manifeste),
            "--dossier-local",
            str(dossier),
            "--sans-stockage",
            "--cache",
            str(tmp_path / "cache"),
        ]
    )
    assert code == 0
    texte = manifeste.read_text(encoding="utf-8")
    assert "\ttrouve\t" in texte
    assert "vérifié sur fichier récupéré manuellement" in texte
