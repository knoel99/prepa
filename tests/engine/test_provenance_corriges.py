"""Les rôles et leurs paramètres accompagnent le corrigé, du moteur au dépôt publié."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from bellecopie.benchmark.grader import compter_mots
from bellecopie.generation import copy as moteur
from bellecopie.llm import GenerationResult
from bellecopie.provenance import (
    AVERTISSEMENT,
    DEPOT_PUBLIC,
    adresses_diff,
    contribution,
    contributions_corrige,
    contributions_redaction,
    etapes_depot,
    provenance_corrige,
    signer_latex,
    signer_markdown,
)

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
        "couverture": {"statut": "partiel", "questions_non_traitees": [7]},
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
    assert export["couverture"] == meta["couverture"]
    assert export["modele"] == meta["modele"]
    assert export["historique"]["modele"] == "modele-B"
    for mode in ["brut", "guide"]:
        md = (dossier / f"{mode}.md").read_text()
        assert f"| Rédaction | {AUTEUR['model']} | high · flex |" in md
        assert f"| Révision | {RELECTEUR['model']} | medium · vitesse non renseignée |" in md
        assert md == (plat / f"corrige-{mode}_{SLUG}.md").read_text()
        assert signer_markdown(md, export["contributions"]) == md
    assert (
        export["contributions"] == json.loads((dossier / "meta.json").read_text())["contributions"]
    )


def test_signature_hors_decompte_apres_la_mention_non_officielle():
    texte = (
        f"# Titre\n\n**Rédaction** · Modèle : ancien\n\n{AVERTISSEMENT}\n\n"
        "**Révision** · Modèle : ancien\n\n**Titre du résumé**\n\nUn résumé."
    )
    signe = signer_markdown(
        texte, contributions_corrige({"provenance": {"redaction": AUTEUR, "revision": RELECTEUR}})
    )
    assert signe.startswith(f"# Titre\n\n{AVERTISSEMENT}\n\n| Rôle |")
    assert "ancien" not in signe
    assert (
        signer_markdown(
            signe,
            contributions_corrige({"provenance": {"redaction": AUTEUR, "revision": RELECTEUR}}),
        )
        == signe
    )
    assert compter_mots(signe, resume=True) == 2


def test_signature_laissee_dans_un_exemple_de_code():
    source = "# Titre\n\nExemple\n\n```md\n**Rédaction** · Modèle : démonstration\n```\n"
    assert signer_markdown(source, [contribution("redaction", AUTEUR)]).endswith(
        source.split("\n\n", 1)[1]
    )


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
    trace = jumeau["contributions"][0]
    assert trace == contribution("redaction", AUTEUR, trace["date"], "Copie générée")
    assert trace["date"]
    if format == "latex":
        assert compilations == [document.read_text()]


def test_reversement_garde_les_tours_publics_et_une_nouvelle_contribution(tmp_path):
    priv = tmp_path / "corriges"
    pub = tmp_path / "public"
    plat = tmp_path / "plat"
    priv.mkdir()
    dossier = pub / "2025/ens" / SLUG
    dossier.mkdir(parents=True)
    auteur = {
        "phase": "redaction",
        "modele": "gpt-6.2-astra",
        "vitesse": "Standard",
        "effort": "ultra",
        "date": "2026-11-18",
        "modifications": True,
        "perimetre": "Brut et guidé, Q1 à Q9",
    }
    relecteur = {
        "phase": "relecture_corrige",
        "tour": 1,
        "modele": "GPT-6.2 Sol",
        "vitesse": None,
        "effort": "high",
        "date": "2026-11-19",
        "modifications": False,
        "perimetre": "Q6",
    }
    retouche = dict(auteur, phase="retouches", vitesse="ultrafast", date="2026-11-20")
    (dossier / "meta.json").write_text(json.dumps({"contributions": [auteur, relecteur]}))
    (priv / f"corrige_{SLUG}.meta.json").write_text(
        json.dumps({"contributions": [auteur, retouche]})
    )
    for mode in ["brut", "guide"]:
        (priv / f"corrige-{mode}_{SLUG}.md").write_text(f"# Test\n\n{AVERTISSEMENT}\n\nRéponse.\n")
    for _ in range(2):
        subprocess.run(
            [sys.executable, "-I", OUTILS / "construire_depot.py", priv, pub], check=True
        )
    subprocess.run([sys.executable, "-I", OUTILS / "vers_publication.py", pub, plat], check=True)
    attendu = [auteur, relecteur, retouche]
    assert json.loads((dossier / "meta.json").read_text())["contributions"] == attendu
    assert json.loads((plat / f"corrige_{SLUG}.meta.json").read_text())["contributions"] == attendu
    md = (dossier / "brut.md").read_text()
    assert "| Rédaction | GPT-6.2 Astra | ultra · standard |" in md
    assert "| Révision (tour 1) | GPT-6.2 Sol | high · vitesse non renseignée |" in md
    assert "| Retouches | GPT-6.2 Astra | ultra · ultrafast |" in md


@pytest.mark.parametrize(
    ("modele", "famille", "attendu"),
    [
        ("claude-opus-5-5", None, "Claude Opus 5.5 Ultra priority"),
        ("claude-opus-4-5-20251101", None, "Claude Opus 4.5 (20251101) Ultra priority"),
        ("gpt-6.2-astra-2026-11-24", None, "GPT-6.2 Astra (2026-11-24) Ultra priority"),
        ("gpt-6", None, "GPT-6 Ultra priority"),
        (None, "GPT-6", "modèle exact non renseigné (famille GPT-6) Ultra priority"),
        (None, None, "modèle non renseigné Ultra priority"),
    ],
)
def test_modele_exact_et_famille_seule_sur_les_deux_exports(modele, famille, attendu):
    journal = [
        {
            "phase": "redaction",
            "modele": modele,
            "famille_modele": famille,
            "effort": "ultra",
            "vitesse": "priority",
        }
    ]
    md = signer_markdown("# Corrigé", journal)
    assert f"| {attendu.removesuffix(' Ultra priority')} | ultra · priority |" in md
    assert attendu in signer_latex("Texte.", journal)


def test_les_couples_des_continuations_gardent_leur_perimetre():
    une = {"model": "gpt-6.2-astra", "service_tier": "priority"}
    deux = {"model": "gpt-6.2-sol", "service_tier": None}
    trois = {"model": "gpt-6.2-sol", "service_tier": "default"}
    interventions = contributions_redaction(
        {"effort": "ultra"},
        [une, une, deux, trois],
        "2026-11-24",
    )
    assert [e["perimetre"] for e in interventions] == [
        "Copie générée, parties 1 à 2",
        "Copie générée, partie 3",
        "Copie générée, partie 4",
    ]
    texte = signer_markdown("# Corrigé", interventions)
    assert "| Rédaction | GPT-6.2 Astra | ultra · priority |" in texte
    assert "| Rédaction | GPT-6.2 Sol | ultra · vitesse non renseignée |" in texte
    assert "| Rédaction | GPT-6.2 Sol | ultra · default |" in texte
    assert all(e["date"] is None for e in interventions)


def test_continuation_qui_omet_le_modele_garde_la_demande_attestee():
    interventions = contributions_redaction(
        {"model": "id-primaire → variante"},
        [
            {"model": None, "service_tier": "priority"},
            {"model": "variante", "service_tier": "default"},
        ],
        "2026-11-24",
        modele_demande="id-primaire",
    )
    assert [(e["modele"], e["vitesse"]) for e in interventions] == [
        ("id-primaire", "priority"),
        ("variante", "default"),
    ]


@pytest.mark.parametrize(
    "mention",
    [
        "*Corrigé rédigé par IA, non officiel.*",
        "*Corrigé rédigé par IA, non officiel. Exemple de production écrite.*",
        "*Épreuve EST MAT 1. Corrigé rédigé par IA, non officiel.*",
    ],
)
def test_reversement_du_stock_garde_sa_mention_et_remplace_les_anciennes_lignes(mention):
    ancien = (
        f"# Épreuve\n\n{mention}\n\n"
        "**Rédaction** · Modèle : GPT-6 (famille) · Effort de raisonnement : non renseigné"
        " · Mode de vitesse : non renseigné\n\n"
        "**Révision** · Modèle : Codex · Effort de raisonnement : non renseigné"
        " · Mode de vitesse : non renseigné\n\nCorps du corrigé.\n"
    )
    meta = {"provenance": {"redaction": {"model": "GPT-6 (famille)"}, "revision": {}}}
    journal = contributions_corrige(meta)
    assert journal[0]["modele"] is None
    assert journal[0]["famille_modele"] == "GPT-6"
    signe = signer_markdown(ancien, journal)
    assert signe.startswith(f"# Épreuve\n\n{mention}\n\n| Rôle |")
    assert signe.count("| Rédaction |") == signe.count("| Révision |") == 1
    assert "Modèle :" not in signe and "modèle exact non renseigné (famille GPT-6)" in signe
    assert signer_markdown(signe, journal) == signe
    assert signe.endswith("Corps du corrigé.\n")


def test_colonne_modifications_lien_vers_le_commit_de_la_revision():
    journal = [contribution("redaction", AUTEUR), contribution("relecture_corrige", RELECTEUR)]
    chemin = "2025/ens/s/guide.md"
    # Révision arrivée au second commit : lien vers ce commit, ancré sur le fichier.
    diffs = adresses_diff(chemin, [("aaa", 1), ("bbb", 2)], 2)
    assert diffs[0] is None and diffs[1].startswith(f"{DEPOT_PUBLIC}/commit/bbb#diff-")
    # Publiée avec la rédaction : pas de diff ; épreuve nouvelle : pas de lien.
    assert adresses_diff(chemin, [("aaa", 2)], 2) == [None, None]
    assert adresses_diff(chemin, [], 2) == [None, None]
    # Versement en cours : historique du fichier.
    assert adresses_diff(chemin, [("aaa", 1)], 2)[1] == f"{DEPOT_PUBLIC}/commits/master/{chemin}"
    lignes = signer_markdown("# T\n\nCorps.\n", journal, diffs).splitlines()
    rangs = [ligne for ligne in lignes if ligne.startswith("| R")][1:]
    assert rangs[0].endswith("| — |") and rangs[1].endswith(f"| [voir le diff]({diffs[1]}) |")
    assert "diff" not in signer_markdown("# T\n\nCorps.\n", journal)


def test_etapes_depot_lit_le_nombre_de_contributions_par_commit(tmp_path):
    def git(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True, capture_output=True)

    git("init", "-q")
    git("config", "user.email", "t@t")
    git("config", "user.name", "t")
    dossier = tmp_path / "2025/ens/s"
    dossier.mkdir(parents=True)
    for n in (1, 2):
        meta = {"contributions": [{"phase": "redaction", "modele": "é"}] * n}
        (dossier / "meta.json").write_text(json.dumps(meta, ensure_ascii=False))
        git("add", ".")
        git("commit", "-q", "-m", str(n))
    assert [n for _, n in etapes_depot(tmp_path, "2025/ens/s")] == [1, 2]
    assert etapes_depot(tmp_path, "2025/ens/autre") == []
