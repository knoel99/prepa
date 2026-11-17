"""Lecture d'un ZIP à répertoire central périmé (archive interne ENM 2025)."""

from __future__ import annotations

import io
import zipfile

import pytest

from bellecopie.corpus.download import _extraire_membre


def _zip(membres: dict[str, bytes]) -> bytes:
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for nom, contenu in membres.items():
            z.writestr(nom, contenu)
    return tampon.getvalue()


def test_zip_sain():
    assert _extraire_membre(_zip({"a.pdf": b"%PDF-un" * 50}), "a.pdf") == b"%PDF-un" * 50


def test_repertoire_central_perime_relu_par_les_en_tetes_locaux():
    sain = _zip({"un.pdf": b"alpha" * 200, "dossier/deux é.pdf": b"beta" * 300})
    # Répertoire central tronqué, comme une archive modifiée après coup : zipfile échoue.
    casse = sain[: sain.rindex(b"PK\x01\x02")] + b"\x00" * 30
    with pytest.raises(zipfile.BadZipFile):
        zipfile.ZipFile(io.BytesIO(casse))
    assert _extraire_membre(casse, "un.pdf") == b"alpha" * 200
    assert _extraire_membre(casse, "dossier/deux é.pdf") == b"beta" * 300


def test_membre_inconnu():
    casse = _zip({"a.pdf": b"x" * 100})
    casse = casse[: casse.rindex(b"PK\x01\x02")] + b"\x00" * 30
    with pytest.raises(KeyError):
        _extraire_membre(casse, "absent.pdf")
