"""Tests hors ligne du classement des réponses de scripts/collecter_manifeste.py."""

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
