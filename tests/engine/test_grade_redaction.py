"""Barème des épreuves rédactionnelles (`bellecopie evaluer --bareme`), sans appel modèle."""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from bellecopie import config
from bellecopie.benchmark import grade
from bellecopie.benchmark.grade_redaction import POIDS_DISSERTATION, POIDS_SYNTHESE


@pytest.mark.parametrize("bareme", list(grade.BAREMES))
def test_grilles_sur_100(bareme):
    assert sum(grade.BAREMES[bareme].values()) == 100


def test_score_questions_inchange():
    """La généralisation garde la formule historique Σ(poids × note)/50."""
    criteres = [{"nom": nom, "note": i + 3} for i, nom in enumerate(grade.POIDS)]
    attendu = round(sum(grade.POIDS[c["nom"]] * c["note"] for c in criteres) / 50, 1)
    assert grade.score_qualite(criteres) == attendu


def test_score_dissertation():
    criteres = [{"nom": nom, "note": 10} for nom in POIDS_DISSERTATION]
    assert grade.score_qualite(criteres, POIDS_DISSERTATION) == 20.0
    criteres[1]["note"] = 0  # Problématique, poids 20
    assert grade.score_qualite(criteres, POIDS_DISSERTATION) == 16.0
    with pytest.raises(ValueError):
        grade.score_qualite(criteres[:3], POIDS_DISSERTATION)


@pytest.mark.parametrize(
    ("bareme", "poids"), [("dissertation", POIDS_DISSERTATION), ("synthese", POIDS_SYNTHESE)]
)
def test_prompt_et_schema(bareme, poids):
    systeme = grade.systeme("BCE", "Culture générale", "ECG", avec_rapport=True, bareme=bareme)
    for nom in poids:
        assert nom in systeme
    assert "Fidélité au rapport du jury" in systeme
    assert "bareme_d_unite" in systeme and "Exactitude" not in systeme
    schema = grade.construire_schema(True, bareme)
    enum = schema["properties"]["criteres"]["items"]["properties"]["nom"]["enum"]
    assert enum == list(poids)
    assert "fautes_orthographe" in schema["required"]
    assert "fautes_orthographe" not in grade.construire_schema(False)["required"]
    # Le barème à questions reste celui de docs/BAREME.md.
    assert "Exactitude" in grade.systeme("X", "Maths A", "MP", False)


def test_synthese_ne_laisse_pas_la_longueur_au_juge():
    systeme = grade.systeme("BCE", "Synthèse de textes", "ECG", False, "synthese")
    assert "Ne retire aucun point pour la longueur" in systeme
    with pytest.raises(ValueError):
        grade.systeme("BCE", "ESH", "ECG", False, "plan")


def _verdict(poids, note_jury=14, fautes=7):
    return {
        "questions": [
            {"question": "Introduction", "credit": "plein", "bluff": False, "motif": "ok"},
            {"question": "Partie I", "credit": "partiel", "bluff": True, "motif": "auteur faux"},
        ],
        "criteres": [{"nom": nom, "note": 7, "justification": "j"} for nom in poids],
        "erreurs_critiques": [{"question": "Partie I", "description": "référence inventée"}],
        "fautes_orthographe": fautes,
        "note_jury": {"note_20": note_jury, "justification": "j"},
        "synthese": "s",
    }


def test_finaliser_synthese_penalites():
    copie = "# T\n\n" + "mot " * 345 + "\n\n*(345 mots)*\n"
    bilan = grade.finaliser(_verdict(POIDS_SYNTHESE), "synthese", copie, mots_cible=300)
    assert bilan["score_qualite_20"] == 14.0
    assert bilan["penalites"] == {
        "mots": 345,
        "mots_cible": 300,
        "longueur": 2,  # 15 mots au-delà de 330 : deux tranches entamées
        "orthographe": 2,  # 7 fautes : 1 point toutes les trois
        "total": 4,
    }
    assert bilan["note_finale_20"] == 10.0
    # Sans consigne de longueur : seule l'orthographe pénalise.
    sans = grade.finaliser(_verdict(POIDS_SYNTHESE), "synthese", copie)
    assert sans["penalites"]["longueur"] == 0 and sans["note_finale_20"] == 12.0
    # Dissertation : aucune pénalité chiffrée automatique.
    assert "penalites" not in grade.finaliser(_verdict(POIDS_DISSERTATION), "dissertation", copie)


def test_cli_dissertation_auto(tmp_path, monkeypatch):
    """`--bareme auto` choisit la grille d'après la matière ; rendu par unité."""
    appels = {}

    class Juge:
        model = "juge-factice"

        def generate(self, system, tache, docs, **kw):
            appels.update(system=system, tache=tache, schema=kw["output_schema"])
            return SimpleNamespace(data=_verdict(POIDS_DISSERTATION), meta={}, text="")

    monkeypatch.setattr(grade, "get_provider", lambda nom: Juge())
    monkeypatch.setattr(config, "EVALUATIONS_DIR", tmp_path / "evaluations")
    sujet = tmp_path / "sujet.pdf"
    sujet.write_bytes(b"%PDF-1.4")
    copie = tmp_path / "copie.md"
    copie.write_text("# Copie\n\nTexte.\n", encoding="utf-8")
    code = grade.main(
        [
            "--sujet", str(sujet), "--copie", str(copie), "--concours", "HEC",
            "--filiere", "ECG", "--matiere", "Culture générale", "--annee", "2025",
        ]
    )  # fmt: skip
    assert code == 0
    assert "Analyse du sujet" in appels["system"] and "unité" in appels["tache"]
    sortie = next((tmp_path / "evaluations").glob("evaluation_*.json"))
    meta = json.loads(sortie.read_text(encoding="utf-8"))["meta"]
    assert meta["bareme"]["gabarit"] == "dissertation"
    assert meta["bareme"]["source"] == "docs/BAREME-DISSERTATION.md"
    assert meta["score_qualite_20"] == 14.0
    rapport = sortie.with_suffix(".md").read_text(encoding="utf-8")
    assert "## Crédit par unité" in rapport and "**Partie I** — référence inventée" in rapport
    assert "7 critères pondérés" in rapport


def test_cli_sortie_non_json_sauvee(tmp_path, monkeypatch):
    """Verdict non parsable : la réponse payée est écrite sous EVALUATIONS_DIR, pas perdue."""

    class Juge:
        model = "juge-factice"

        def generate(self, system, tache, docs, **kw):
            return SimpleNamespace(data=None, meta={}, text="réponse brute du juge")

    monkeypatch.setattr(grade, "get_provider", lambda nom: Juge())
    monkeypatch.setattr(config, "EVALUATIONS_DIR", tmp_path / "evaluations")
    sujet = tmp_path / "sujet.pdf"
    sujet.write_bytes(b"%PDF-1.4")
    copie = tmp_path / "copie.md"
    copie.write_text("# Copie\n", encoding="utf-8")
    code = grade.main(
        [
            "--sujet", str(sujet), "--copie", str(copie), "--concours", "HEC",
            "--filiere", "ECG", "--matiere", "Culture générale", "--annee", "2025",
        ]
    )  # fmt: skip
    assert code == 1
    brut = next((tmp_path / "evaluations").glob("evaluation_*_brut_*.txt"))
    assert brut.read_text(encoding="utf-8") == "réponse brute du juge"
