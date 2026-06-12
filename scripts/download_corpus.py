#!/usr/bin/env python3
"""Télécharge (ou vérifie) tous les PDF du corpus.

Usage :
    python scripts/download_corpus.py              # télécharge les URLs connues
    python scripts/download_corpus.py --dry-run    # affiche sans télécharger
    python scripts/download_corpus.py --status     # inventaire local uniquement
    python scripts/download_corpus.py --force      # re-télécharge même si présent

Pour ajouter un PDF : renseigner son URL dans le dictionnaire CORPUS ci-dessous.
Laisser la chaîne vide si l'URL n'est pas encore connue.
"""

from __future__ import annotations
import argparse
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------------------
# Manifeste — renseigner l'URL face à chaque destination.
# Format : "chemin/relatif/depuis/racine.pdf": "https://...",
# ---------------------------------------------------------------------------
CORPUS: dict[str, str] = {

    # ── ENS Maths C/D 2020 ─────────────────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_SUJET_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_SUJET_MATHS_D.pdf": "",
    "rapports-jury/x-ens_mp_maths_2020/2020_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── ENS Maths C/D 2021 ─────────────────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_SUJET_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_SUJET_MATHS_D.pdf": "",
    "rapports-jury/x-ens_mp_maths_2021/2021_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── X Maths A/B 2022 ───────────────────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_A_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_A_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_SUJET_MATHS_B_X.pdf": "",
    "rapports-jury/x-ens_mp_maths_2022/2022_MP_RAPPORT_MATHS_B_X.pdf": "",

    # ── X Maths B 2023 (rapport seul) ──────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2023/2023_MP-MPI_RAPPORT_MATHS_B_X.pdf": "",

    # ── X Maths B 2024 (rapport seul) ──────────────────────────────────────
    "rapports-jury/x-ens_mp_maths_2024/2024_MP-MPI_RAPPORT_MATHS_B_X.pdf": "",

    # ── ENS inter-ENS ──────────────────────────────────────────────────────
    "rapports-jury/x-ens_inter-ens/2017_MP_ENS_RAPPORT_MATHS_C.pdf": "",
    "rapports-jury/x-ens_inter-ens/2023_MP_ENS_RAPPORT_MATHS_D.pdf": "",

    # ── Centrale-Supélec ───────────────────────────────────────────────────
    "rapports-jury/centrale_mp_maths-1_2022/2022_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "rapports-jury/centrale_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_CENTRALE.pdf": "",
    "rapports-jury/centrale_pc_maths-1_2022/2022_PC_RAPPORT_MATHS-1_CENTRALE.pdf": "",

    # ── Mines-Ponts ────────────────────────────────────────────────────────
    "rapports-jury/mines_mp_maths-1_2023/2023_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "rapports-jury/mines_mp_maths-1_2024/2024_MP_RAPPORT_MATHS-1_MINES.pdf": "",
    "rapports-jury/mines_mp_maths-1_2025/2025_MP_RAPPORT_MATHS-1_MINES.pdf": "",

    # ── CCINP ──────────────────────────────────────────────────────────────
    "rapports-jury/_autres-banques/ccinp/2023_MP_ECRIT_Maths_2.pdf": "",
    "rapports-jury/_autres-banques/ccinp/2024_MP_ECRIT_Maths_1.pdf": "",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true",
                        help="affiche ce qui serait fait sans télécharger")
    parser.add_argument("--status", action="store_true",
                        help="affiche l'état local de chaque fichier (présent / manquant / URL inconnue)")
    parser.add_argument("--force", action="store_true",
                        help="re-télécharge même les fichiers déjà présents")
    args = parser.parse_args()

    ok = skip = missing_url = errors = 0

    for rel, url in CORPUS.items():
        dest = ROOT / rel
        present = dest.exists()

        if args.status:
            if present:
                print(f"  ✅  {rel}")
            elif not url:
                print(f"  ❓  {rel}  (URL inconnue)")
            else:
                print(f"  ❌  {rel}")
            continue

        if not url:
            print(f"  [URL manquante]  {rel}")
            missing_url += 1
            continue

        if present and not args.force:
            print(f"  [déjà présent]   {rel}")
            skip += 1
            continue

        if args.dry_run:
            print(f"  [dl]  {rel}")
            print(f"        ← {url}")
            ok += 1
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"  [dl]  {rel} ...", end="", flush=True)
        try:
            urllib.request.urlretrieve(url, dest)
            print(f"  OK ({dest.stat().st_size // 1024} ko)")
            ok += 1
        except Exception as exc:
            print(f"  ERREUR : {exc}")
            dest.unlink(missing_ok=True)
            errors += 1

    if not args.status:
        print()
        print(f"Résumé : {ok} téléchargé(s), {skip} déjà présent(s), "
              f"{missing_url} URL manquante(s), {errors} erreur(s).")
        if missing_url:
            print("→ Renseigner les URLs dans scripts/download_corpus.py (dictionnaire CORPUS).")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
