"""Couverture V1 Maths A : manifeste, PDF locaux, corrigés générés. Aucun réseau."""

from __future__ import annotations

import json

from bellecopie.corpus.couverture import lignes_maths_a, markdown_couverture
from bellecopie.corpus.index import chemins_epreuve
from bellecopie.corpus.v1 import CONCOURS_CANONIQUE, FILIERE, MATIERE
from bellecopie.generation.meta import construire_meta


def _par_annee():
    return {ligne.annee: ligne for ligne in lignes_maths_a()}


def test_manifeste_complet_sauf_rapport_2026():
    lignes = _par_annee()
    assert set(lignes) == set(range(2010, 2027))
    for annee, ligne in lignes.items():
        assert ligne.concours == CONCOURS_CANONIQUE
        assert ligne.filiere == FILIERE
        assert ligne.matiere == MATIERE
        assert ligne.slug == f"x-ens_mp_maths-a_{annee}"
        assert ligne.sujet_url
        if annee == 2026:
            assert ligne.rapport_url is None
        else:
            assert ligne.rapport_url
        chemins = chemins_epreuve(MATIERE, annee)
        assert ligne.sujet_local is chemins.sujet.is_file()
        assert ligne.rapport_local is chemins.rapport.is_file()


def test_markdown_signale_le_trou_2026():
    texte = markdown_couverture(lignes_maths_a())
    assert "x-ens_mp_maths-a_2026" in texte
    assert "sans URL de rapport : 2026" in texte
    assert texte.count("polytechnique.edu") >= 1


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
