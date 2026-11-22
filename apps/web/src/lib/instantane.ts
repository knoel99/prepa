// Catalogue entier, lu côté serveur d'un seul appel (`GET /api/catalog/instantane/`,
// contrat v1, `apps/api/catalog/instantane.py`), mis en cache 60 s par `lireJson`.
// Pages, routes, sitemap et MCP filtrent ensuite en mémoire (`recherche.ts`).
import { cache } from "react";

import { lireJson } from "./api";
import type { FicheInstantane, Instantane } from "./recherche";

/** Fiches de l'instantané ; `null` si l'API ne répond pas ou change de contrat. */
export const lireInstantane = cache(async (): Promise<FicheInstantane[] | null> => {
  try {
    const brut = await lireJson<Instantane>("instantane/");
    return brut.version === 1 && Array.isArray(brut.fiches) ? brut.fiches : null;
  } catch {
    return null;
  }
});
