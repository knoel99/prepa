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
