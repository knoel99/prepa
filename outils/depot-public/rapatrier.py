"""Rapatrie dans data/generated/corriges les corrigés modifiés sur le dépôt public.

    python3 -I rapatrier.py <checkout du dépôt public> <data/generated/corriges> <slug> [<slug> ...]

Inverse de construire_depot.py pour le Markdown et les figures : <année>/<banque>/<slug>/brut.md
devient corrige-brut_<slug>.md (guide.md : corrige-guide_<slug>.md), les liens figures/<nom>
redeviennent figures/<slug>/<nom>, les SVG/PDF de figures/ vont dans figures/<slug>/, et la liste
« figures » du meta.json public remplace celle de corrige_<slug>.meta.json (le reste de la meta
privée est conservé). Les .tex et .pdf des corrigés ne sont pas copiés : on les régénère
(bellecopie exporter-corriges --pdf).
"""

import json
import shutil
import sys
from pathlib import Path

PUB = Path(sys.argv[1])
DST = Path(sys.argv[2])
NATURES = {"brut": "corrige-brut", "guide": "corrige-guide"}

for slug in sys.argv[3:]:
    dossiers = list(PUB.glob(f"*/*/{slug}"))
    if len(dossiers) != 1:
        sys.exit(f"{slug} : {len(dossiers)} dossier(s) trouvé(s) dans {PUB}")
    src = dossiers[0]
    meta_f = DST / f"corrige_{slug}.meta.json"
    if not meta_f.exists():
        sys.exit(f"{slug} : {meta_f} absent (épreuve inconnue de prepa)")
    for court, prefixe in NATURES.items():
        texte = (src / f"{court}.md").read_text()
        (DST / f"{prefixe}_{slug}.md").write_text(texte.replace("](figures/", f"](figures/{slug}/"))
    figs = src / "figures"
    if figs.is_dir():
        cible = DST / "figures" / slug
        cible.mkdir(parents=True, exist_ok=True)
        for f in figs.iterdir():
            if f.is_file() and f.suffix in (".svg", ".pdf"):
                shutil.copy2(f, cible / f.name)
    pub = json.loads((src / "meta.json").read_text())
    meta = json.loads(meta_f.read_text())
    figures = [
        dict(f, fichier=f["fichier"].replace("figures/", f"figures/{slug}/", 1))
        for f in pub.get("figures", [])
    ]
    if figures != meta.get("figures", []):  # ne réécrit pas une meta inchangée
        meta["figures"] = figures
        meta_f.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print(slug, ": rapatrié")
