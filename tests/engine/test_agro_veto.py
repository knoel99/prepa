"""Écrits Agro-Véto 2015–2026 : le registre couvre les pages officielles."""

from __future__ import annotations

from urllib.parse import urlsplit

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.disciplines import disciplines

_HOTE = "concours-agro-veto.fr"
_FACSIMILE_2022 = "https://egpc.fr/pdf/9463/agro-veto-2022-composition-de-francais-enonce-9463.pdf"


def _agro():
    return [ep for ep in BANQUES_EXTERNES if ep.concours == "Agro-Véto"]


def _annees(filiere: str, matiere: str) -> set[int]:
    return {
        ep.annee
        for ep in _agro()
        if ep.filiere == filiere and ep.matiere == matiere and ep.sujet_url
    }


def test_les_series_publiees_sont_au_registre():
    assert _annees("BCPST", "Maths") == set(range(2015, 2027))
    assert _annees("BCPST", "Anglais") == set(range(2015, 2027))
    # 2015 : la page ne publie que des rapports, pas de sujet.
    assert _annees("BCPST", "Biologie") == set(range(2016, 2027))
    assert _annees("TB", "SVT") == set(range(2015, 2027))
    assert _annees("TB", "Anglais") == set(range(2015, 2027))
    assert _annees("TB", "Biotechnologies") == set(range(2015, 2027))
    assert _annees("Licence", "Chimie") == set(range(2016, 2027))
    assert 2015 not in _annees("Licence", "Chimie")
    assert _annees("BCPST", "Chimie") >= {2023, 2024, 2025, 2026}
    assert _annees("BCPST", "SVT") == set(range(2016, 2027))


def test_urls_officielles_et_disciplines():
    for ep in _agro():
        assert disciplines(ep.concours, ep.filiere, ep.matiere), ep
        for url in (ep.sujet_url, ep.rapport_url):
            if not url or url == _FACSIMILE_2022:
                continue
            assert urlsplit(url).scheme == "https", url
            assert urlsplit(url).hostname and urlsplit(url).hostname.endswith(_HOTE), url
        assert ep.sujet_url, ep
