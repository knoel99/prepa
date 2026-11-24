"""Couverture V1 Maths A : manifeste, PDF locaux, corrigés générés. Aucun réseau."""

from __future__ import annotations

import json

from bellecopie.corpus.couverture import lignes_maths_a, markdown_couverture
from bellecopie.corpus.index import chemins_epreuve
from bellecopie.corpus.v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE
from bellecopie.generation.meta import construire_meta


def _par_annee():
    return {ligne.annee: ligne for ligne in lignes_maths_a()}


def test_sources_du_manifeste_par_session():
    lignes = _par_annee()
    assert set(lignes) == set(range(2010, 2027))
    for annee, ligne in lignes.items():
        assert ligne.concours == CONCOURS_CANONIQUE
        assert ligne.filiere == FILIERE
        assert ligne.matiere == MATIERE
        assert ligne.slug == f"x-ens_mp_maths-a_{annee}"
        assert ligne.sujet_url
        assert bool(ligne.rapport_url) is (annee not in {2010, 2013, 2015})
        chemins = chemins_epreuve(MATIERE, annee)
        assert ligne.sujet_local is chemins.sujet.is_file()
        assert ligne.rapport_local is chemins.rapport.is_file()


def test_un_ancien_rapport_local_de_math_c_ne_sert_plus_pour_math_a(tmp_path, monkeypatch):
    from bellecopie import config
    from bellecopie.corpus.manifest import CORPUS

    monkeypatch.setattr(config, "ANNALES_DIR", tmp_path / "annales")
    epreuve = chemins_epreuve("Maths A", 2014)
    epreuve.rapport.parent.mkdir(parents=True)
    (epreuve.rapport.parent / "2014_MP_RAPPORT_MATHS_A_X.pdf").write_bytes(b"ancien rapport C")
    assert not epreuve.rapport.is_file()
    assert CORPUS[epreuve.rapport.relative_to(tmp_path).as_posix()].endswith(
        "14_mp_rap_ecrit_maths_a.pdf"
    )


def test_markdown_couverture_complete():
    texte = markdown_couverture(lignes_maths_a())
    assert "x-ens_mp_maths-a_2026" in texte
    assert "Rapport de jury connu au manifeste : **14/17**" in texte
    assert "sans URL de rapport" in texte
    assert texte.count("polytechnique.edu") >= 2


def test_detecte_un_corrige_local(tmp_path):
    annee = 2022
    slug = f"x-ens_mp_maths-a_{annee}"
    meta = construire_meta(
        epreuve={
            "concours": CONCOURS_CANONIQUE,
            "filiere": FILIERE,
            "matiere": MATIERE,
            "annee": annee,
        },
        meta_run={"modele": {"provider": "opus", "model": "claude-opus-4-8"}},
        copie_nom=f"copie_{slug}_opus.md",
        audit_nom=f"analyse_{slug}_opus.md",
        copie_caracteres=12,
        est_corrige=True,
    )
    (tmp_path / f"copie_{slug}_opus.meta.json").write_text(json.dumps(meta), encoding="utf-8")
    brut = construire_meta(
        epreuve={
            "concours": CONCOURS_CANONIQUE,
            "filiere": FILIERE,
            "matiere": MATIERE,
            "annee": annee,
        },
        meta_run={"modele": {"provider": "haiku", "model": "claude-haiku-4-5"}},
        copie_nom=f"copie_{slug}_haiku.md",
        audit_nom=None,
        copie_caracteres=4,
        brut=True,
    )
    (tmp_path / f"copie_{slug}_haiku.meta.json").write_text(json.dumps(brut), encoding="utf-8")

    ligne = next(item for item in lignes_maths_a(copies_dir=tmp_path) if item.annee == annee)
    assert ligne.corriges == ("opus",)
    assert ligne.copies_ia == ("haiku",)
    texte = markdown_couverture(lignes_maths_a(copies_dir=tmp_path))
    assert "| 2022 |" in texte
    assert "opus" in texte.split("| 2022 |", 1)[1].split("\n", 1)[0]
