"""Contrôle de forme des figures des corrigés (scripts/verifier_corriges.py)."""

from __future__ import annotations

import importlib.util
import json
import shutil
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[2]
DEMO = RACINE / "apps" / "api" / "catalog" / "fixtures" / "demo"
SLUG = "demo_mp_maths-a_2024"
FIG = f"figures/{SLUG}/q3-projection-orthogonale.svg"


@pytest.fixture
def verif(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "verifier_corriges", RACINE / "scripts" / "verifier_corriges.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for nom in (
        f"corrige_{SLUG}.meta.json",
        f"corrige-brut_{SLUG}.md",
        f"corrige-guide_{SLUG}.md",
        f"revue_{SLUG}.md",
    ):
        shutil.copy(DEMO / nom, tmp_path / nom)
    shutil.copytree(DEMO / "figures", tmp_path / "figures")
    monkeypatch.setattr(module, "DOSSIER", tmp_path)
    return module, tmp_path


def _erreurs_figures(module, dossier):
    erreurs, alertes = module.verifier(SLUG)
    return [
        e for e in erreurs if "figure" in e.lower() or "image" in e.lower() or ".svg" in e
    ], alertes


def test_demo_conforme(verif):
    module, dossier = verif
    erreurs, _ = _erreurs_figures(module, dossier)
    assert erreurs == []


@pytest.mark.parametrize(
    "image,attendu",
    [
        ("![x](data:image/png;base64,AAA)", "data:"),
        ("![x](/figures/corriges/demo/a.svg)", "absolu"),
        ("![x](https://exemple.org/a.svg)", "absolu"),
        ("![x](figures/autre_slug/a.svg)", "hors contrat"),
        (f"![x](figures/{SLUG}/absente.svg)", "absente"),
        ('<svg viewBox="0 0 1 1"></svg>', "HTML brut"),
        ('<img src="a.svg">', "HTML brut"),
    ],
)
def test_images_refusees(verif, image, attendu):
    module, dossier = verif
    brut = dossier / f"corrige-brut_{SLUG}.md"
    brut.write_text(brut.read_text(encoding="utf-8") + f"\n\n{image}\n", encoding="utf-8")
    erreurs, _ = module.verifier(SLUG)
    assert any(attendu in e for e in erreurs), erreurs


def test_concordance_meta(verif):
    module, dossier = verif
    meta_path = dossier / f"corrige_{SLUG}.meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    meta["figures"] = [{"fichier": f"figures/{SLUG}/fantome.svg"}]
    meta_path.write_text(json.dumps(meta), encoding="utf-8")
    erreurs, _ = module.verifier(SLUG)
    assert any("absente de figures[]" in e and FIG in e for e in erreurs)
    assert any("non citée" in e and "fantome" in e for e in erreurs)


@pytest.mark.parametrize(
    "svg,attendu",
    [
        ("<svg><script>alert(1)</script></svg>", "<script>"),
        ('<svg onload="alert(1)"></svg>', "on…="),
        ('<svg><image href="https://x.org/a.png"/></svg>', "externe"),
        ('<svg><use xlink:href="other.svg#a"/></svg>', "externe"),
        ("<svg><style>@font-face{src:url(https://x.org/f.woff)}</style></svg>", "externe"),
    ],
)
def test_svg_dangereux(verif, svg, attendu):
    module, dossier = verif
    (dossier / FIG).write_text(svg, encoding="utf-8")
    erreurs, _ = module.verifier(SLUG)
    assert any(attendu in e for e in erreurs), erreurs


def test_svg_sain_avec_police_embarquee_et_texte_onde(verif):
    module, dossier = verif
    (dossier / FIG).write_text(
        '<svg xmlns="http://www.w3.org/2000/svg"><style>@font-face{font-family:F;'
        'src:url(data:font/woff2;base64,AAAA)}</style><defs><marker id="m"/></defs>'
        '<path marker-end="url(#m)"/><text>onde = 3</text></svg>',
        encoding="utf-8",
    )
    erreurs, _ = _erreurs_figures(module, dossier)
    assert erreurs == []


def test_svg_lourd_alerte(verif):
    module, dossier = verif
    (dossier / FIG).write_text("<svg>" + " " * (401 * 1024) + "</svg>", encoding="utf-8")
    erreurs, alertes = _erreurs_figures(module, dossier)
    assert erreurs == []
    assert any("400 Ko" in a for a in alertes)
