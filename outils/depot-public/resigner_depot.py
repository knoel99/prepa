"""Re-signe les corrigés déjà publiés : tableau des modèles et liens de diff, un commit par épreuve.

    python3 -I resigner_depot.py <checkout complet de corriges-concours> [slug ...]

Lit les contributions de chaque meta.json, réécrit l'en-tête de brut.md et guide.md
(provenance.signer_markdown) et commite chaque épreuve modifiée à part. Les épreuves sans
contributions sont laissées telles quelles. Demande l'historique complet du dépôt.
"""

import json
import subprocess
import sys
from pathlib import Path

# En mode -I, seul le paquet de ce checkout de confiance est ajouté aux imports.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from bellecopie.provenance import adresses_diff, etapes_depot, signer_markdown  # noqa: E402

DST = Path(sys.argv[1])
SLUGS = set(sys.argv[2:])
TRAILER = (
    "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
    "Claude-Session: https://claude.ai/code/session_019DLE2VWzk5iJj3sSKi8Yuf"
)
signees = 0
for meta_f in sorted(DST.glob("[0-9][0-9][0-9][0-9]/*/*/meta.json")):
    dossier = meta_f.parent
    if SLUGS and dossier.name not in SLUGS:
        continue
    contributions = json.loads(meta_f.read_text(encoding="utf-8")).get("contributions") or []
    if not contributions:
        continue
    rel = dossier.relative_to(DST).as_posix()
    etapes = etapes_depot(DST, rel)
    if etapes is None:
        sys.exit("Historique tronqué : lancer git fetch --unshallow d'abord.")
    modifies = []
    for court in ("brut", "guide"):
        fichier = dossier / f"{court}.md"
        if not fichier.is_file():
            continue
        ancien = fichier.read_text(encoding="utf-8")
        diffs = adresses_diff(f"{rel}/{court}.md", etapes, len(contributions))
        nouveau = signer_markdown(ancien, contributions, diffs)
        if nouveau != ancien:
            fichier.write_text(nouveau, encoding="utf-8")
            modifies.append(str(fichier))
    if modifies:
        subprocess.run(["git", "-C", str(DST), "add", "--", *modifies], check=True)
        message = f"{dossier.name} : signature (tableau des modèles, liens de diff)" + TRAILER
        subprocess.run(["git", "-C", str(DST), "commit", "-q", "-m", message], check=True)
        signees += 1
print(f"{signees} épreuves re-signées")
