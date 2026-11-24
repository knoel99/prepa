"""Les rôles et leurs paramètres accompagnent le corrigé, du moteur au dépôt publié."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from bellecopie.benchmark.grader import compter_mots
from bellecopie.generation import copy as moteur
from bellecopie.llm import GenerationResult
from bellecopie.provenance import AVERTISSEMENT, provenance_corrige, signer_markdown

OUTILS = Path(__file__).resolve().parents[2] / "outils/depot-public"
SLUG = "ens_mp_physique_2025"
AUTEUR = {"provider": "openai", "model": "modele-A", "effort": "high", "service_tier": "flex"}
RELECTEUR = {"provider": "codex", "model": "modele-B", "effort": "medium", "service_tier": None}


def test_ancienne_revue_ne_devient_pas_redaction():
    meta = {
        "source": {"copie": "copie_source.tex"},
        "revue": {},
        "modele": {
            "provider": "session",
            "model": "relecteur",
            "speed": "standard",
            "effort": "max",
        },
    }
    signatures = provenance_corrige(meta)
    assert signatures["redaction"] == dict.fromkeys(AUTEUR)
    assert signatures["revision"] == {
        "provider": "session",
        "model": "relecteur",
        "effort": None,
        "service_tier": None,
    }


def test_versement_et_publication_de_la_paire(tmp_path):
    corr = tmp_path / "corriges"
    copies = tmp_path / "copies"
    public = tmp_path / "public"
    plat = tmp_path / "publication"
    corr.mkdir()
    copies.mkdir()
    nom = f"copie_{SLUG}_large.tex"
    (copies / Path(nom).with_suffix(".meta.json")).write_text(
        json.dumps(
            {
                "provenance": {"redaction": AUTEUR},
                "modele": {"model": "alias-configure"},
            }
        )
    )
    meta = {
        "slug": SLUG,
        "epreuve": {"matiere": "Physique"},
        "questions": 7,
        "source": {"copie": nom},
        "modele": {"provider": "codex", "model": "modele-B"},
        "provenance": {"revision": RELECTEUR},
        "revision": {"date": "2025-10-02", "modele": "modele-B"},
    }
    (corr / f"corrige_{SLUG}.meta.json").write_text(json.dumps(meta))
    for mode in ["brut", "guide"]:
        (corr / f"corrige-{mode}_{SLUG}.md").write_text("# Physique\n\nSolution.\n")
    subprocess.run([sys.executable, "-I", OUTILS / "construire_depot.py", corr, public], check=True)
    subprocess.run([sys.executable, "-I", OUTILS / "vers_publication.py", public, plat], check=True)
    dossier = public / "2025/ens" / SLUG
    signatures = {"redaction": AUTEUR, "revision": RELECTEUR}
    export = json.loads((plat / f"corrige_{SLUG}.meta.json").read_text())
    assert json.loads((dossier / "meta.json").read_text())["provenance"] == signatures
    assert export["provenance"] == signatures
    assert export["modele"] == meta["modele"]
    assert export["historique"]["modele"] == "modele-B"
    for mode in ["brut", "guide"]:
        md = (dossier / f"{mode}.md").read_text()
        assert (
            f"**Rédaction** · Modèle : {AUTEUR['model']}"
            " · Effort de raisonnement : high · Mode de vitesse : flex" in md
        )
        assert (
            f"**Révision** · Modèle : {RELECTEUR['model']}"
            " · Effort de raisonnement : medium · Mode de vitesse : non renseigné" in md
        )
        assert md == (plat / f"corrige-{mode}_{SLUG}.md").read_text()
        assert signer_markdown(md, signatures) == md


def test_signature_hors_decompte_apres_la_mention_non_officielle():
    texte = (
        f"# Titre\n\n**Rédaction** · Modèle : ancien\n\n{AVERTISSEMENT}\n\n"
        "**Révision** · Modèle : ancien\n\n**Titre du résumé**\n\nUn résumé."
    )
    signe = signer_markdown(texte, {"redaction": AUTEUR, "revision": RELECTEUR})
    assert signe.startswith(f"# Titre\n\n{AVERTISSEMENT}\n\n**Rédaction**")
    assert "ancien" not in signe
    assert signer_markdown(signe, {"redaction": AUTEUR, "revision": RELECTEUR}) == signe
    assert compter_mots(signe, resume=True) == 2


def test_signature_laissee_dans_un_exemple_de_code():
    source = "# Titre\n\nExemple\n\n```md\n**Rédaction** · Modèle : démonstration\n```\n"
    assert signer_markdown(source, {"redaction": AUTEUR}).endswith(source.split("\n\n", 1)[1])


@pytest.mark.parametrize("format", ["md", "latex"])
def test_corrige_cli_signe_sans_modifier_la_reponse_du_modele(monkeypatch, tmp_path, format):
    class Fournisseur:
        name = "essai"
        model = "alias"

        def generate(self, *args):
            return GenerationResult(
                "<copie>Solution.</copie>",
                {
                    "modele": {"provider": self.name},
                    "parametres_effectifs": AUTEUR,
                    "duree_hms": "0 min 01 s",
                },
            )

    monkeypatch.setattr(moteur, "get_provider", lambda _: Fournisseur())
    monkeypatch.setattr(moteur.config, "COPIES_DIR", tmp_path)
    from bellecopie.generation import latex

    compilations = []
    monkeypatch.setattr(latex, "compiler", lambda chemin: compilations.append(chemin.read_text()))
    examen = moteur.ExamContext("ENS", "MP", "Physique", 2025, tmp_path / "s", tmp_path / "r")
    document = moteur.produce_copy(examen, format=format)
    assert "modele-A" in document.read_text() and "flex" in document.read_text()
    assert "Révision" not in document.read_text()
    jumeau = json.loads(document.with_suffix(".meta.json").read_text())
    assert jumeau["provenance"] == {"redaction": AUTEUR}
    if format == "latex":
        assert compilations == [document.read_text()]
