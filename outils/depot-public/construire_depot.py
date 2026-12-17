"""Verse dans le dépôt public des corrigés tout juste générés par le moteur (sans revues).

    python3 -I construire_depot.py <data/generated/corriges> <checkout de corriges-concours>

Une fois versés, les corrigés vivent dans knoel99/corriges-concours, seule source : on ne les
modifie plus dans prepa. Seuls le Markdown, les figures SVG et une méta publique sont écrits ;
les .tex et .pdf sont compilés par scripts/exporter du dépôt public (docs/DEPOT-PUBLIC.md).
INDEX.md est réécrit à partir de toutes les épreuves présentes dans le dépôt cible.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

# En mode -I, seul le paquet de ce checkout de confiance est ajouté aux imports.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from bellecopie.provenance import (  # noqa: E402
    adresses_diff,
    contributions_corrige,
    jumeau_copie,
    provenance_corrige,
    signer_markdown,
)

SRC = Path(sys.argv[1])
DST = Path(sys.argv[2])
COURT = (
    subprocess.run(
        ["git", "-C", str(DST), "rev-parse", "--is-shallow-repository"],
        capture_output=True,
        text=True,
    ).stdout.strip()
    == "true"
)  # historique tronqué : pas de lien plutôt qu'un lien faux
NATURES = {"brut": "corrige-brut", "guide": "corrige-guide"}
lignes = []
for meta_f in sorted(SRC.glob("corrige_*.meta.json")):
    slug = meta_f.name[len("corrige_") : -len(".meta.json")]
    meta = json.loads(meta_f.read_text())
    banque, annee = slug.split("_")[0], slug.rsplit("_", 1)[1]
    cible = DST / annee / banque / slug
    cible.mkdir(parents=True, exist_ok=True)
    source = jumeau_copie(SRC, slug, (meta.get("source") or {}).get("copie"))
    copie = json.loads(source.read_text(encoding="utf-8")) if source else {}
    meta_cible = cible / "meta.json"
    precedent = json.loads(meta_cible.read_text(encoding="utf-8")) if meta_cible.is_file() else {}
    contributions = contributions_corrige(meta, copie, precedent.get("contributions"))
    for court, prefixe in NATURES.items():
        texte = (SRC / f"{prefixe}_{slug}.md").read_text()
        fichier = cible / f"{court}.md"
        texte = texte.replace(f"](figures/{slug}/", "](figures/")
        diffs = None
        rel = fichier.relative_to(DST).as_posix()
        if fichier.is_file() and not COURT:
            # Diff de chaque révision sur le fichier : il faut tout l'historique du dépôt.
            ancien = fichier.read_text(encoding="utf-8")
            commits = subprocess.run(
                ["git", "-C", str(DST), "log", "--reverse", "--format=%H", "--", rel],
                capture_output=True,
                text=True,
            ).stdout.split()
            if signer_markdown(ancien, contributions) != signer_markdown(texte, contributions):
                commits.append("master")  # le versement en cours ajoute un commit
            diffs = adresses_diff(rel, commits, len(contributions))
        fichier.write_text(signer_markdown(texte, contributions, diffs), encoding="utf-8")
    figs = SRC / "figures" / slug
    if figs.is_dir():
        (cible / "figures").mkdir(exist_ok=True)
        for f in figs.iterdir():
            if f.is_file() and f.suffix == ".svg":
                shutil.copy2(f, cible / "figures" / f.name)
    pub = {
        "slug": slug,
        "epreuve": meta.get("epreuve"),
        "questions": meta.get("questions"),
        "redaction": meta.get("redaction") or "Corrigé rédigé par IA, non officiel.",
        "contributions": contributions,
        "figures": [
            dict(f, fichier=f["fichier"].replace(f"figures/{slug}/", "figures/"))
            for f in meta.get("figures", [])
        ],
    }
    provenance = provenance_corrige(meta, copie)
    if any(any(role.values()) for role in provenance.values()) or meta.get("provenance"):
        pub["provenance"] = provenance
    # Garder les identifiants historiques pour les consommateurs existants, sans
    # verser les journaux ou les autres champs privés de la session de correction.
    if isinstance(meta.get("modele"), dict):
        pub["modele"] = {
            cle: meta["modele"][cle] for cle in ("provider", "model") if cle in meta["modele"]
        }
    if isinstance(meta.get("revision"), dict):
        pub["revision"] = {
            cle: meta["revision"][cle] for cle in ("date", "modele") if cle in meta["revision"]
        }
    couverture = meta.get("couverture", precedent.get("couverture"))
    if isinstance(couverture, dict):
        pub["couverture"] = couverture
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
