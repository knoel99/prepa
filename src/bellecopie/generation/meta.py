"""Contrat des `.meta.json` jumeaux des copies — point de vérité unique du format.

Écrit par le moteur (`produce_copy` → `construire_meta`) et lu par la pipeline
d'ingestion Django (`ingest_catalog` → `lire_meta`). Toute évolution du format se
fait ici, couverte des deux côtés (tests/engine/test_meta.py et tests Django).
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

# Préfixe courant des fichiers de copie + ancien « corrige_ » (rétro-compatibilité).
PREFIXES = ("copie_", "corrige_")


def construire_meta(
    epreuve: dict,
    meta_run: dict,
    copie_nom: str,
    audit_nom: str | None,
    copie_caracteres: int,
    brut: bool = False,
    est_corrige: bool = False,
) -> dict:
    """Construit le dict du `.meta.json` jumeau d'une copie (aucune écriture disque).

    epreuve : {"concours", "filiere", "matiere", "annee"} ; meta_run : métadonnées
    techniques du run (usage, coût, durée, modèle), fusionnées au premier niveau.
    """
    return {
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "epreuve": epreuve,
        "mode": "brut" if brut else "complet",
        # Distinction à deux termes : corrigé (rapport du jury injecté) vs copie IA.
        "type": "corrigé" if est_corrige else "copie IA",
        **meta_run,
        "sorties": {
            "copie": copie_nom,
            "audit": audit_nom,
            "copie_caracteres": copie_caracteres,
        },
    }


def lire_meta(path: Path) -> dict:
    """Charge un `.meta.json` et normalise les variantes historiques du format.

    Garanties en sortie : `sorties["copie"]` (repli sur l'ancienne clé « corrige »)
    et `est_corrige` (champ `type` ; repli sur la présence d'un audit pour les métas
    antérieures au champ). Lève json.JSONDecodeError / KeyError si le format est cassé.
    """
    meta = json.loads(path.read_text(encoding="utf-8"))
    sorties = meta["sorties"]
    sorties["copie"] = sorties.get("copie") or sorties.get("corrige")
    meta["est_corrige"] = (
        meta["type"] == "corrigé" if "type" in meta else bool(sorties.get("audit"))
    )
    return meta
