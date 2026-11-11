"""URL officielles : fiches par filière d'une épreuve commune (hors X)."""

from __future__ import annotations

from bellecopie.corpus import urls
from bellecopie.corpus.banques import EpreuveExterne

_COMMUNE = EpreuveExterne(
    "Banque Test",
    "MP-PC-PSI",
    "Français",
    2026,
    "https://exemple.invalid/francais.pdf",
    "https://exemple.invalid/rapport.pdf",
)
_PROPRE = EpreuveExterne("Banque Test", "MP", "Maths", 2026, "https://exemple.invalid/maths.pdf")


def test_fiche_composite_et_fiches_par_filiere(monkeypatch):
    monkeypatch.setattr(urls, "BANQUES_EXTERNES", [_COMMUNE, _PROPRE])
    attendu = ("https://exemple.invalid/francais.pdf", "https://exemple.invalid/rapport.pdf")
    assert urls.urls_epreuve("Banque Test", "MP-PC-PSI", "Français", 2026) == attendu
    for filiere in ("MP", "PC", "PSI"):
        assert urls.urls_epreuve("Banque Test", filiere, "Français", 2026) == attendu


def test_filiere_hors_epreuve_commune(monkeypatch):
    monkeypatch.setattr(urls, "BANQUES_EXTERNES", [_COMMUNE, _PROPRE])
    assert urls.urls_epreuve("Banque Test", "MPI", "Français", 2026) == (None, None)
    assert urls.urls_epreuve("Banque Test", "PC", "Maths", 2026) == (None, None)
    assert urls.urls_epreuve("Banque Test", "MP", "Maths", 2026) == (
        "https://exemple.invalid/maths.pdf",
        None,
    )


def test_fiche_x_aux_libelles_de_cle_r2():
    """Fiche par filière créée depuis R2 : `x-ens` / `informatique-b` (prod, 2026-11)."""
    attendu = urls.urls_epreuve("X-ENS", "MP-PC-PSI", "Informatique B", 2026)
    assert attendu[0]
    for filiere in ("mp", "pc", "psi"):
        assert urls.urls_epreuve("x-ens", filiere, "informatique-b", 2026) == attendu
    assert urls.urls_epreuve("x", "mp", "physique-et-si", 2026) == urls.urls_epreuve(
        "X", "MP", "Physique et SI", 2026
    )
    assert urls.urls_epreuve("x-ens", "mp", "matiere-inconnue", 2026) == (None, None)


def test_fiche_externe_aux_libelles_de_cle_r2(monkeypatch):
    monkeypatch.setattr(urls, "BANQUES_EXTERNES", [_COMMUNE, _PROPRE])
    attendu = ("https://exemple.invalid/francais.pdf", "https://exemple.invalid/rapport.pdf")
    assert urls.urls_epreuve("banque-test", "pc", "francais", 2026) == attendu
