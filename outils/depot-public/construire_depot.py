"""Construit l'arborescence du dépôt public des corrigés (sans rapports ni revues).

    python3 -I construire_depot.py <data/generated/corriges> <dépôt cible>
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
        tex = SRC / f"{prefixe}_{slug}.tex"
        if tex.exists():
            t = tex.read_text().replace(f"{{figures/{slug}/", "{figures/")
            (cible / f"{court}.tex").write_text(t)
        pdf = SRC / f"{prefixe}_{slug}.pdf"
        if pdf.exists():
            shutil.copy2(pdf, cible / f"{court}.pdf")
    figs = SRC / "figures" / slug
    if figs.is_dir():
        (cible / "figures").mkdir(exist_ok=True)
        for f in figs.iterdir():
            if f.is_file() and f.suffix in (".svg", ".pdf"):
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
    (cible / "meta.json").write_text(json.dumps(pub, ensure_ascii=False, indent=2) + "\n")
    e = meta.get("epreuve") or {}
    conc, fil, mat = e.get("concours", banque), e.get("filiere", ""), e.get("matiere", "")
    lignes.append((annee, banque, conc, fil, mat, slug))

with open(DST / "INDEX.md", "w") as out:
    out.write("# Index des corrigés\n\n| Année | Concours | Filière | Épreuve | Brut | Guidé |\n")
    out.write("|---|---|---|---|---|---|\n")
    for annee, banque, conc, fil, mat, slug in lignes:
        p = f"{annee}/{banque}/{slug}"
        out.write(
            f"| {annee} | {conc} | {fil} | {mat} | [md]({p}/brut.md) · [pdf]({p}/brut.pdf)"
            f" | [md]({p}/guide.md) · [pdf]({p}/guide.pdf) |\n"
        )
print(len(lignes), "épreuves")
