// Catalogue entier, lu côté serveur d'un seul appel (`GET /api/catalog/instantane/`,
// contrat v1, `apps/api/catalog/instantane.py`), mis en cache 5 min par `lireJson`.
// Pages, routes, sitemap et MCP filtrent ensuite en mémoire (`recherche.ts`).
import { cache } from "react";

import { lireJson } from "./api";
import type { FicheInstantane, Instantane } from "./recherche";

// Dernière copie valide, par processus : une panne de l'API sert le catalogue d'avant
// au lieu de « momentanément indisponible ».
let dernierBon: FicheInstantane[] | null = null;

/** Fiches de l'instantané ; la dernière copie valide si l'API échoue ; `null` sans aucune. */
export const lireInstantane = cache(async (): Promise<FicheInstantane[] | null> => {
  try {
    const brut = await lireJson<Instantane>("instantane/");
    if (brut.version === 1 && Array.isArray(brut.fiches)) dernierBon = brut.fiches;
    else return dernierBon;
  } catch {
    // La dernière copie, ci-dessous.
  }
  return dernierBon;
});
