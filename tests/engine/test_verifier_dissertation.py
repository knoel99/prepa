"""Contrôle des corrigés rédactionnels (scripts/verifier_corriges.py, gabarits dissertation et
synthèse de docs/CORRIGES.md), sans affaiblir celui des corrigés à questions."""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[2]
DEMO = RACINE / "apps" / "api" / "catalog" / "fixtures" / "demo"
DOCTRINE = RACINE / "docs" / "CORRIGES.md"
AVERT = "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*"


@pytest.fixture
def verif(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "verifier_corriges", RACINE / "scripts" / "verifier_corriges.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "DOSSIER", tmp_path)
    return module, tmp_path


def _gabarit_doctrine(nom: str) -> str:
    """Bloc de code de la sous-section « Corrigé guidé — gabarit <nom> » de la doctrine."""
    texte = DOCTRINE.read_text(encoding="utf-8")
    debut = texte.index(f"### Corrigé guidé — gabarit {nom}")
    m = re.search(r"```\n(.*?)```", texte[debut:], re.S)
    assert m, nom
    return m.group(1)


def _guide(nom: str) -> str:
    gabarit = _gabarit_doctrine(nom)
    lignes = gabarit.splitlines()
    # Titre, puis l'avertissement, comme tout corrigé publié.
    return "\n".join([lignes[0], "", AVERT, *lignes[1:]]) + "\n" + "Développement. " * 600


def _brut_dissertation() -> str:
    paragraphe = "Un paragraphe argumenté, avec une référence exacte et un exemple daté. " * 12
    return (
        "# HEC ECG — Culture générale 2025 · Corrigé brut\n\n"
        f"{AVERT}\n\n"
        "**Problématique** : faut-il sauver les images ?\n\n"
        f"{paragraphe}\n\n* * *\n\n{paragraphe}\n\n* * *\n\n{paragraphe}\n"
    )


def _brut_synthese(mots: int = 300) -> str:
    return (
        "# HEC ECG — Synthèse de textes 2025 · Corrigé brut\n\n"
        f"{AVERT}\n\n"
        "**Problématique** : la crise écologique renouvelle-t-elle l'action politique ?\n\n"
        + "Sand, Macé et Morizot se répondent. " * 40
        + f"\n\n*({mots} mots)*\n"
    )


def _ecrire(
    dossier: Path,
    slug: str,
    matiere: str,
    gabarit: str | None,
    brut: str,
    guide: str,
    **meta_en_plus,
) -> None:
    meta = {
        "slug": slug,
        "epreuve": {"concours": "HEC", "filiere": "ECG", "matiere": matiere, "annee": 2025},
        "modele": {"provider": "claude-code", "model": "x"},
        "source": {},
        "sorties": {},
        "revue": {},
        "questions": 0,
        **meta_en_plus,
    }
    if gabarit is not None:
        meta["gabarit"] = gabarit
    (dossier / f"corrige_{slug}.meta.json").write_text(json.dumps(meta), encoding="utf-8")
    (dossier / f"corrige-brut_{slug}.md").write_text(brut, encoding="utf-8")
    (dossier / f"corrige-guide_{slug}.md").write_text(guide, encoding="utf-8")
    (dossier / f"revue_{slug}.md").write_text("# Revue\n", encoding="utf-8")


DISS = "hec_ecg_culture-generale_2025"
SYNT = "hec_ecg_synthese-de-textes_2025"


def test_gabarit_dissertation_de_la_doctrine_conforme(verif):
    module, dossier = verif
    _ecrire(
        dossier,
        DISS,
        "Culture générale",
        "dissertation",
        _brut_dissertation(),
        _guide("dissertation"),
    )
    erreurs, alertes = module.verifier(DISS)
    assert erreurs == []
    assert not any("Solution" in a or "Partie" in a for a in alertes), alertes


def test_gabarit_synthese_de_la_doctrine_conforme(verif):
    module, dossier = verif
    _ecrire(
        dossier,
        SYNT,
        "Synthèse de textes",
        "synthese",
        _brut_synthese(),
        _guide("synthèse"),
        consignes={"mots": 300, "tolerance": 0.1},
    )
    erreurs, alertes = module.verifier(SYNT)
    assert erreurs == []
    assert not any("très court" in a for a in alertes), alertes


def test_resume_de_texte_accepte_au_gabarit_synthese(verif):
    """Résumé de texte (BCE ECT, ECRICOME ECG) : gabarit synthèse accepté, nombre de mots
    contrôlé ; le gabarit à questions est refusé pour cette matière."""
    module, dossier = verif
    slug = "bce_ect_resume-de-texte-icn-isc_2026"
    matiere = "Résumé de texte (ICN-ISC)"
    _ecrire(
        dossier,
        slug,
        matiere,
        "synthese",
        _brut_synthese(),
        _guide("synthèse"),
        consignes={"mots": 300, "tolerance": 0.1},
    )
    erreurs, _ = module.verifier(slug)
    assert erreurs == []
    _ecrire(dossier, slug, matiere, "questions", _brut_synthese(), _guide("synthèse"))
    erreurs, _ = module.verifier(slug)
    assert any("demande le gabarit 'synthese'" in e for e in erreurs), erreurs


def test_matiere_redactionnelle_sans_gabarit_refusee(verif):
    module, dossier = verif
    _ecrire(dossier, DISS, "Culture générale", None, _brut_dissertation(), _guide("dissertation"))
    erreurs, _ = module.verifier(DISS)
    assert any("demande le gabarit 'dissertation'" in e for e in erreurs), erreurs


def test_gabarit_inconnu_ou_mal_place(verif):
    module, dossier = verif
    _ecrire(dossier, DISS, "Culture générale", "plan", _brut_dissertation(), _guide("dissertation"))
    assert any("gabarit 'plan' inconnu" in e for e in module.verifier(DISS)[0])
    _ecrire(
        dossier,
        DISS,
        "Maths approfondies",
        "dissertation",
        _brut_dissertation(),
        _guide("dissertation"),
    )
    assert any("demande le gabarit 'questions'" in e for e in module.verifier(DISS)[0])


def test_dissertation_defauts_refuses(verif):
    module, dossier = verif
    brut = _brut_dissertation().replace("* * *", "## I. Première partie", 1)
    guide = (
        _guide("dissertation")
        .replace("## Références et exemples", "## Bibliographie")
        .replace("### Partie II — <idée directrice>", "Partie II")
    )
    _ecrire(dossier, DISS, "Culture générale", "dissertation", brut, guide, questions=12)
    erreurs, _ = module.verifier(DISS)
    texte = "\n".join(erreurs)
    assert "questions = 12, attendu 0" in texte
    assert "titre « ## … » dans la copie rédigée" in texte
    assert "« ## Références et exemples » absente" in texte
    assert "1 « ### Partie », il en faut deux ou trois" in texte


def test_synthese_nombre_de_mots(verif):
    module, dossier = verif
    sans = _brut_synthese().replace("*(300 mots)*", "")
    _ecrire(dossier, SYNT, "Synthèse de textes", "synthese", sans, _guide("synthèse"))
    assert any("nombre de mots" in e for e in module.verifier(SYNT)[0])
    _ecrire(
        dossier,
        SYNT,
        "Synthèse de textes",
        "synthese",
        _brut_synthese(345),
        _guide("synthèse"),
        consignes={"mots": 300, "tolerance": 0.1},
    )
    assert any("345 mots annoncés, hors de [270, 330]" in e for e in module.verifier(SYNT)[0])
    # Sans consigne de longueur, l'annonce suffit.
    _ecrire(
        dossier, SYNT, "Synthèse de textes", "synthese", _brut_synthese(345), _guide("synthèse")
    )
    assert module.verifier(SYNT)[0] == []


def test_corrige_a_questions_inchange(verif):
    """La démo (maths, sans `gabarit`) reste conforme : aucun contrôle rédactionnel."""
    module, dossier = verif
    slug = "demo_mp_maths-a_2024"
    for nom in (
        f"corrige_{slug}.meta.json",
        f"corrige-brut_{slug}.md",
        f"corrige-guide_{slug}.md",
        f"revue_{slug}.md",
    ):
        shutil.copy(DEMO / nom, dossier / nom)
    shutil.copytree(DEMO / "figures", dossier / "figures")
    erreurs, _ = module.verifier(slug)
    assert erreurs == []


def test_module_redaction_charge_par_chemin(verif):
    module, _ = verif
    assert module._REDACTION is not None
    assert module._REDACTION.gabarit_corrige("ESH") == "dissertation"


def _documents_choix():
    brut = _brut_dissertation().split("**Problématique**", 1)[1]
    brut = "**Problématique**" + brut
    guide = (
        "## Présentation du sujet" + _guide("dissertation").split("## Présentation du sujet", 1)[1]
    )
    guide = re.sub(r"^#{2,5}(?=\s)", lambda m: "#" + m.group(), guide, flags=re.M)
    prefixe = f"# Questions contemporaines\n\n{AVERT}\n\n"
    return (
        prefixe + "\n".join(f"## Sujet {i} — Intitulé {i}\n\n{brut}" for i in (1, 2)),
        prefixe + "\n".join(f"## Sujet {i} — Intitulé {i}\n\n{guide}" for i in (1, 2)),
    )


def _ecrire_choix(dossier, brut, guide, choix=None):
    choix = (
        choix if choix is not None else [{"numero": i, "intitule": f"Intitulé {i}"} for i in (1, 2)]
    )
    _ecrire(
        dossier,
        "iep_1a_questions-contemporaines_2025",
        "Questions contemporaines",
        "dissertation",
        brut,
        guide,
        sujets_au_choix=choix,
    )


def test_deux_dissertations_au_choix_conformes(verif):
    module, dossier = verif
    _ecrire_choix(dossier, *_documents_choix())
    erreurs, alertes = module.verifier("iep_1a_questions-contemporaines_2025")
    assert erreurs == []
    assert not any("Partie" in a or "Solution" in a for a in alertes)


def test_reperes_alphabetiques_officiels_conserves(verif):
    module, dossier = verif
    brut, guide = (
        t.replace("Sujet 1", "Sujet A").replace("Sujet 2", "Sujet B") for t in _documents_choix()
    )
    choix = [
        {"numero": i, "repere": repere, "intitule": f"Intitulé {repere}"}
        for i, repere in enumerate(("A", "B"), 1)
    ]
    _ecrire_choix(dossier, brut, guide, choix)
    assert module.verifier("iep_1a_questions-contemporaines_2025")[0] == []
    choix[1]["repere"] = "A"
    _ecrire_choix(dossier, brut, guide, choix)
    assert module.verifier("iep_1a_questions-contemporaines_2025")[0]


@pytest.mark.parametrize("defaut", ["absent", "double", "ordre", "sans_plan", "vide", "niveau"])
def test_une_option_ne_compense_pas_l_autre(verif, defaut):
    module, dossier = verif
    brut, guide = _documents_choix()
    if defaut == "absent":
        guide = guide.split("## Sujet 2", 1)[0]
    elif defaut == "double":
        guide = guide.replace("## Sujet 2", "## Sujet 1")
    elif defaut == "ordre":
        guide = guide.replace("## Sujet 1", "## Sujet 3")
    elif defaut == "sans_plan":
        avant, apres = guide.split("## Sujet 2", 1)
        guide = avant + "## Sujet 2" + apres.replace("### Plan détaillé", "### Repères")
    elif defaut == "vide":
        brut = brut[: brut.index("## Sujet 2")] + "## Sujet 2\n"
    else:
        guide = guide.replace("### Analyse du sujet", "## Analyse du sujet")
    _ecrire_choix(dossier, brut, guide)
    assert module.verifier("iep_1a_questions-contemporaines_2025")[0]


@pytest.mark.parametrize(
    "choix", [[], [{}], [{"numero": 1, "intitule": ""}] * 2, [{"numero": 2, "intitule": "A"}] * 2]
)
def test_metadonnees_des_options_invalides(verif, choix):
    module, dossier = verif
    _ecrire_choix(dossier, *_documents_choix(), choix=choix)
    assert module.verifier("iep_1a_questions-contemporaines_2025")[0]
