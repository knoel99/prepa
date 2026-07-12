"""Contrat des .meta.json (generation/meta.py) : aller-retour écrire → lire,
et normalisation des variantes historiques (clé « corrige », méta sans « type »)."""

from __future__ import annotations

import json

from bellecopie.generation.meta import PREFIXES, construire_meta, lire_meta

EPREUVE = {"concours": "X-ENS", "filiere": "MP", "matiere": "Maths A", "annee": 2022}


def _ecrire(tmp_path, meta: dict):
    p = tmp_path / "copie_x.meta.json"
    p.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return p


def test_aller_retour_corrige(tmp_path):
    meta = construire_meta(
        epreuve=EPREUVE,
        meta_run={"modele": {"provider": "opus", "model": "claude-opus-4-8"}, "cout_usd": 1.5},
        copie_nom="copie_x.md",
        audit_nom="analyse_x.md",
        copie_caracteres=42,
        est_corrige=True,
    )
    lu = lire_meta(_ecrire(tmp_path, meta))
    assert lu["epreuve"] == EPREUVE
    assert lu["sorties"]["copie"] == "copie_x.md"
    assert lu["type"] == "corrigé"
    assert lu["est_corrige"] is True


def test_aller_retour_copie_ia_sans_audit(tmp_path):
    meta = construire_meta(
        epreuve=EPREUVE,
        meta_run={"modele": {"provider": "haiku", "model": "claude-haiku-4-5"}},
        copie_nom="copie_x.md",
        audit_nom=None,
        copie_caracteres=42,
        brut=True,
    )
    lu = lire_meta(_ecrire(tmp_path, meta))
    assert lu["mode"] == "brut"
    assert lu["est_corrige"] is False


def test_legacy_cle_corrige_et_sans_type(tmp_path):
    """Métas antérieures : clé « corrige » au lieu de « copie », pas de champ « type »
    (⇒ corrigé ssi un audit est présent)."""
    legacy = {"epreuve": EPREUVE, "sorties": {"corrige": "corrige_x.md", "audit": "analyse_x.md"}}
    lu = lire_meta(_ecrire(tmp_path, legacy))
    assert lu["sorties"]["copie"] == "corrige_x.md"
    assert lu["est_corrige"] is True

    legacy_sans_audit = {"epreuve": EPREUVE, "sorties": {"corrige": "corrige_x.md", "audit": None}}
    lu = lire_meta(_ecrire(tmp_path, legacy_sans_audit))
    assert lu["est_corrige"] is False


def test_prefixes():
    assert PREFIXES == ("copie_", "corrige_")
