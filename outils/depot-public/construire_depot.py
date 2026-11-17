"""Verse dans le dépôt public des corrigés tout juste générés par le moteur (sans revues).

    python3 -I construire_depot.py <data/generated/corriges> <checkout de corriges-concours>

Une fois versés, les corrigés vivent dans knoel99/corriges-concours, seule source : on ne les
modifie plus dans prepa. Seuls le Markdown, les figures SVG et une méta publique sont écrits ;
les .tex et .pdf sont compilés par scripts/exporter du dépôt public (docs/DEPOT-PUBLIC.md).
INDEX.md est réécrit à partir de toutes les épreuves présentes dans le dépôt cible.
"""
import json
import shutil
import sys
from pathlib import Path

SRC = Path(sys.argv[1])
DST = Path(sys.argv[2])
NATURES = {"brut": "corrige-brut", "guide": "corrige-guide"}
lignes = []
for meta_f in sorted(SRC.glob("corrige_*.meta.json")):
    slug = meta_f.name[len("corrige_") : -len(".meta.json")]
    meta = json.loads(meta_f.read_text())
    banque, annee = slug.split("_")[0], slug.rsplit("_", 1)[1]
    cible = DST / annee / banque / slug
    cible.mkdir(parents=True, exist_ok=True)
    for court, prefixe in NATURES.items():
        texte = (SRC / f"{prefixe}_{slug}.md").read_text()
        (cible / f"{court}.md").write_text(texte.replace(f"](figures/{slug}/", "](figures/"))
    figs = SRC / "figures" / slug
    if figs.is_dir():
        (cible / "figures").mkdir(exist_ok=True)
        for f in figs.iterdir():
            if f.is_file() and f.suffix == ".svg":
                shutil.copy2(f, cible / "figures" / f.name)
    modele = (meta.get("modele") or {}).get("model", "?")
    pub = {
        "slug": slug,
        "epreuve": meta.get("epreuve"),
        "questions": meta.get("questions"),
        "redaction": f"IA ({modele}), relue et révisée par IA",
        "figures": [
            dict(f, fichier=f["fichier"].replace(f"figures/{slug}/", "figures/"))
            for f in meta.get("figures", [])
        ],
    }
    if "sujets_au_choix" in meta:
        pub["sujets_au_choix"] = meta["sujets_au_choix"]
    (cible / "meta.json").write_text(json.dumps(pub, ensure_ascii=False, indent=2) + "\n")
    print(slug, ": versé")

for meta_f in sorted(DST.glob("[0-9][0-9][0-9][0-9]/*/*/meta.json")):
    pub = json.loads(meta_f.read_text())
    dossier = meta_f.parent
    slug, banque, annee = dossier.name, dossier.parent.name, dossier.parent.parent.name
    e = pub.get("epreuve") or {}
    conc, fil, mat = e.get("concours", banque), e.get("filiere", ""), e.get("matiere", "")
    lignes.append((annee, banque, conc, fil, mat, slug))

with open(DST / "INDEX.md", "w") as out:
    out.write("# Index des corrigés\n\n| Année | Concours | Filière | Épreuve | Brut | Guidé |\n")
    out.write("|---|---|---|---|---|---|\n")
    for annee, banque, conc, fil, mat, slug in sorted(lignes, key=lambda x: x[5]):
        p = f"{annee}/{banque}/{slug}"
        out.write(
            f"| {annee} | {conc} | {fil} | {mat} | [md]({p}/brut.md) | [md]({p}/guide.md) |\n"
        )
print(len(lignes), "épreuves dans l'index")
