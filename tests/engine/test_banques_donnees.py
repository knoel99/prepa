"""Registre par fichier (`corpus/banques_donnees/<banque>_<annee>.py`) — hors-ligne."""

from __future__ import annotations

import importlib
import io
import pkgutil
import re
import subprocess
import sys
import zipfile
from dataclasses import replace
from urllib.parse import urlsplit

import pytest

from bellecopie.corpus import banques, banques_donnees, download
from bellecopie.corpus.banques import BANQUES_EXTERNES, epreuves_session
from bellecopie.corpus.banques_donnees._mines import mines
from bellecopie.corpus.index import chemins_epreuve, slug

_MODULES = sorted(
    m.name for m in pkgutil.iter_modules(banques_donnees.__path__) if not m.name.startswith("_")
)


_RECUEILS = {
    "ena_annexe_oger": range(1949, 2001),
    "hec_maths_ii_historiques": range(1978, 2004),
}


def _epreuves(nom: str):
    return importlib.import_module(f"{banques_donnees.__name__}.{nom}").EPREUVES


def test_noms_de_fichier_banque_annee():
    assert _MODULES, "aucun fichier de données"
    for nom in _MODULES:
        assert nom in _RECUEILS or re.fullmatch(
            r"[a-z0-9]+(?:_[a-z0-9]+)*_(?:18|19|20)\d\d", nom
        ), nom


@pytest.mark.parametrize("nom", _MODULES)
def test_annee_et_urls_de_chaque_fichier(nom):
    annees = _RECUEILS[nom] if nom in _RECUEILS else (int(nom.rsplit("_", 1)[1]),)
    epreuves = _epreuves(nom)
    assert epreuves, nom
    for e in epreuves:
        assert e.annee in annees, (nom, e)
        for url in (e.sujet_url, e.rapport_url):
            if url:
                assert urlsplit(url).scheme == "https", (nom, url)
                assert " " not in url, (nom, url)
        # Les titres peuvent aussi être publiés dans une annexe du rapport du jury.
        if not e.sujet_url:
            assert e.rapport_url and any(
                piece.onglet == "rapport" and piece.url.startswith(e.rapport_url + "#page=")
                for piece in e.documents_complementaires
            ), (nom, e)


def test_agregation_complete_et_unique():
    """Tous les fichiers entrent une fois au registre, et aucun slug n'y est en double —
    y compris face aux listes 2026 historiques de `banques.py`."""
    attendues = [e for nom in _MODULES for e in _epreuves(nom)]
    assert banques._epreuves_des_fichiers() == attendues
    slugs = [slug(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES]
    assert len(slugs) == len(set(slugs))
    for e in attendues:
        assert e in BANQUES_EXTERNES


def test_resolution_hors_x_et_sessions():
    for e in banques._epreuves_des_fichiers():
        ce = chemins_epreuve(e.matiere, e.annee, e.concours, e.filiere)
        extension = "txt" if e.sujet_format == "html" else "pdf"
        assert ce.sujet.as_posix().endswith(f"{e.dossier}/sujet.{extension}"), e
    annees = {ep.annee for ep in banques._epreuves_des_fichiers()}
    for annee in annees:
        session = epreuves_session(annee)
        for e in banques._epreuves_des_fichiers():
            if e.annee == annee:
                assert (e.concours, e.filiere, e.matiere) in session


def test_import_direct_d_un_fichier_de_donnees():
    """Importer un fichier de données avant `banques` ne le trouve pas à moitié initialisé."""
    nom = f"{banques_donnees.__name__}.{_MODULES[0]}"
    code = f"import {nom} as m; from bellecopie.corpus.banques import BANQUES_EXTERNES as b; "
    code += "assert m.EPREUVES and all(e in b for e in m.EPREUVES)"
    subprocess.run([sys.executable, "-c", code], check=True)


def test_mines_membre_percent_encode():
    e = mines(2017, "MP", "Informatique", "https://x.fr/2017.zip", "2017/MP-2017/Info MP.pdf", None)
    assert e.sujet_url == "https://x.fr/2017.zip#2017/MP-2017/Info%20MP.pdf"
    assert e.telechargements() == {f"{e.dossier}/sujet.pdf": e.sujet_url}


def _zip(membres: dict[str, bytes]) -> bytes:
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w") as z:
        for nom, data in membres.items():
            z.writestr(nom, data)
    return tampon.getvalue()


def test_telechargement_d_un_membre_et_d_une_archive_imbriquee(monkeypatch, tmp_path):
    interne = _zip({"SI/SUJET SI.pdf": b"%PDF-interne"})
    archive = _zip({"2019/Maths é.pdf": b"%PDF-maths", "2019/SI.zip": interne})
    appels: list[str] = []

    def _faux(url: str) -> bytes:
        appels.append(url)
        return archive

    monkeypatch.setattr(download, "_archive", _faux)
    dest = tmp_path / "a.pdf"
    e = mines(2019, "MP", "Maths 1", "https://x.fr/2019.zip", "2019/Maths é.pdf", None)
    download._telecharger(e.sujet_url, dest)
    assert dest.read_bytes() == b"%PDF-maths"
    e = mines(2019, "MP", "SI", "https://x.fr/2019.zip", "2019/SI.zip#SI/SUJET SI.pdf", None)
    download._telecharger(e.sujet_url, dest)
    assert dest.read_bytes() == b"%PDF-interne"
    assert appels == ["https://x.fr/2019.zip"] * 2


def test_page_du_fascicule_conservee_dans_la_fiche_seule():
    sujet = "https://banque.fr/sujets.pdf"
    rapport = "https://banque.fr/jury.pdf"
    ep = banques.EpreuveExterne(
        "BEL", "BL", "Anglais", 2026, sujet + "#page=9", rapport + "#page=2"
    )
    assert ep.sujet_url == sujet + "#page=9"
    assert ep.rapport_url == rapport + "#page=2"
    assert ep.telechargements() == {
        f"{ep.dossier}/sujet.pdf": sujet,
        f"{ep.dossier}/rapport.pdf": rapport,
    }


def test_lien_de_telechargement_cdg_aura_seul_vaut_pdf():
    cdg = "https://www.cdg-aura.fr/file/6356/download?token=MXifFdsS"
    ep = banques.EpreuveExterne("CDG", "Administrative", "Note", 2019, cdg)
    assert ep.telechargements() == {f"{ep.dossier}/sujet.pdf": cdg}
    ailleurs = replace(ep, sujet_url="https://www.cdg59.fr/file/6356/download?token=MXifFdsS")
    assert ailleurs.telechargements() == {}


def test_options_de_rennes_conservent_la_page_et_telechargent_le_fascicule():
    options = [
        e
        for e in BANQUES_EXTERNES
        if e.concours == "ENS Rennes" and e.filiere == "D-E" and e.annee == 2026
    ]
    maths = next(e for e in options if e.matiere == "Mathématiques appliquées")
    droit = next(e for e in options if e.matiere == "Droit public")
    assert maths.sujet_url.endswith("#page=5")
    assert maths.rapport_url and "option-mathe-matiques" in maths.rapport_url
    assert droit.sujet_url.endswith("#page=3")
    langues = {"Allemand": 2, "Anglais": 5, "Espagnol": 8, "Italien": 11}
    assert {e.matiere: e.sujet_url.split("#")[-1] for e in options if e.matiere in langues} == {
        matiere: f"page={page}" for matiere, page in langues.items()
    }
    document = maths.sujet_url.partition("#")[0]
    assert banques.est_pdf_rennes(maths.sujet_url)
    assert droit.telechargements()[f"{droit.dossier}/sujet.pdf"] == document
    assert maths.telechargements()[f"{maths.dossier}/sujet.pdf"] == document


def test_x_1985_1989_gardes_et_options_historiques():
    from bellecopie.corpus.disciplines import disciplines
    from bellecopie.corpus.index import slugs_rattaches

    sujets = {
        ep.dossier.removeprefix("annales/"): ep
        for ep in BANQUES_EXTERNES
        if ep.concours == "X" and 1985 <= ep.annee <= 1989
    }
    assert len(sujets) == 30
    assert sum(ep.modalite == "écrit" for ep in sujets.values()) == 26
    assert sum(ep.modalite == "pratique" for ep in sujets.values()) == 4
    for ep in sujets.values():
        assert disciplines(ep.concours, ep.filiere, ep.matiere) == ("maths",)
        assert ep.telechargements() == {f"{ep.dossier}/sujet.pdf": ep.sujet_url}
        assert ep.rapport_url is None
        assert ep.documents_complementaires[-1].url.startswith("https://www.legifrance.gouv.fr/")
    ta = [ep for ep in sujets.values() if ep.filiere == "TA"]
    assert len(ta) == 13
    assert all("Mines-Ponts (X, option T.A.)" in ep.sujet_provenance for ep in ta)
    assert {ep.annee for ep in ta if ep.modalite == "pratique"} == set(range(1985, 1989))
    assert "x_ta_premiere-epreuve-de-mathematiques_1989" not in sujets
    assert "x_p-prime_premiere-composition-de-mathematiques_1985" not in sujets
    for rang, annee in [("deuxieme", 1987), ("premiere", 1989)]:
        suffixe = f"{rang}-composition-de-mathematiques_{annee}"
        commun = f"x_m-prime-p-prime_{suffixe}"
        assert slugs_rattaches(sujets[commun]) == [
            commun,
            f"x_m-prime_{suffixe}",
            f"x_p-prime_{suffixe}",
        ]
