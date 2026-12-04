"""Arborescence du dépôt public → dossier plat que publie sync_docs_to_r2 (--corriges-dir).

    python3 -I vers_publication.py <checkout de corriges-concours> <dossier de sortie>

Le dépôt public (knoel99/corriges-concours) est la seule source des corrigés. Pour chaque
<année>/<banque>/<slug>/ (meta.json, brut.md, guide.md, figures/*.svg, et les brut/guide.tex
et .pdf compilés par scripts/exporter juste avant), écrit dans la sortie :

    corrige-brut_<slug>.md    corrige-brut_<slug>.tex    corrige-brut_<slug>.pdf
    corrige-guide_<slug>.md   corrige-guide_<slug>.tex   corrige-guide_<slug>.pdf
    corrige_<slug>.meta.json  (slug, epreuve, questions, historique, figures, sorties)
    figures/<slug>/<nom>.svg

Les images `](figures/<nom>.svg)` du Markdown deviennent `](figures/<slug>/<nom>.svg)`, la forme
qu'attendent ingest_catalog et sync_corriges. Un lien textuel vers une figure reçoit son URL
publique. Si un dossier de filière simple devient commun, ses images reçoivent également
leur URL publique, utilisable sur toutes ses fiches.
Le .tex garde ses chemins relatifs
(figures/<nom>.pdf), comme les .tex publiés jusqu'ici. Bibliothèque standard seulement.
"""

import json
import shutil
import sys
from pathlib import Path

# Importer le code de publication du site, y compris sous python -I.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "apps/api"))
from catalog.corriges import reecrire_figures  # noqa: E402

NATURES = {"brut": "corrige-brut", "guide": "corrige-guide"}


def convertir(depot: Path, sortie: Path) -> int:
    sortie.mkdir(parents=True, exist_ok=True)
    n = 0
    for meta_f in sorted(depot.glob("[0-9][0-9][0-9][0-9]/*/*/meta.json")):
        src = meta_f.parent
        pub = json.loads(meta_f.read_text(encoding="utf-8"))
        slug = pub.get("slug") or src.name
        if slug != src.name:
            sys.exit(f"{src} : slug {slug!r} différent du nom du dossier")
        sorties = {}
        images = "relatives"
        # Une publication étendue à d’autres filières conserve les dessins sous le
        # nom de son dossier. Un lien public fonctionne aussi sur les fiches ajoutées.
        segments = slug.split("_")
        filieres = str((pub.get("epreuve") or {}).get("filiere", "")).casefold().split("-")
        if len(segments) == 4 and len(filieres) > 1 and segments[1] in filieres:
            images = "publiques"
        for court, prefixe in NATURES.items():
            md = src / f"{court}.md"
            if not md.exists():
                sys.exit(f"{md} absent")
            texte = reecrire_figures(
                md.read_text(encoding="utf-8"), slug, images_du_depot=images
            ).contenu
            (sortie / f"{prefixe}_{slug}.md").write_text(texte, encoding="utf-8")
            sorties[f"corrige_{court}"] = f"{prefixe}_{slug}.md"
            for ext in (".tex", ".pdf"):
                export = src / f"{court}{ext}"
                if export.exists():
                    shutil.copy2(export, sortie / f"{prefixe}_{slug}{ext}")
        figures = src / "figures"
        if figures.is_dir():
            cible = sortie / "figures" / slug
            cible.mkdir(parents=True, exist_ok=True)
            for f in sorted(figures.iterdir()):
                if f.is_file() and f.suffix == ".svg":
                    shutil.copy2(f, cible / f.name)
        revision = pub.get("revision")
        if not isinstance(revision, dict):
            revision = {}
        relecture = revision.get("relecture_independante")
        if (
            isinstance(relecture, dict)
            and isinstance(relecture.get("date"), str)
            and relecture.get("modele")
            and relecture["date"] >= str(revision.get("date") or "")
        ):
            revision = relecture
        meta = {
            "slug": slug,
            "epreuve": pub.get("epreuve"),
            "questions": pub.get("questions"),
            "redaction": pub.get("redaction"),
            "historique": {
                "dossier": src.relative_to(depot).as_posix(),
                "date": revision.get("date") or pub.get("date_revision"),
                "modele": revision.get("modele"),
            },
            "figures": [
                dict(f, fichier=f["fichier"].replace("figures/", f"figures/{slug}/", 1))
                for f in pub.get("figures", [])
            ],
            "sorties": sorties,
        }
        for cle in ("contributions", "provenance", "modele", "couverture"):
            if cle in pub:
                meta[cle] = pub[cle]
        (sortie / f"corrige_{slug}.meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        n += 1
    return n


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__.split("\n\n")[1])
    print(convertir(Path(sys.argv[1]), Path(sys.argv[2])), "épreuves converties")
