// Catalogue entier, lu côté serveur d'un seul appel (`GET /api/catalog/instantane/`,
// contrat v1, `apps/api/catalog/instantane.py`). Pages, routes, sitemap et MCP filtrent
// ensuite en mémoire (`recherche.ts`).
//
// Une seule copie décodée par processus (`memoPartage`), relue au plus chaque minute :
// toutes les requêtes la partagent, au lieu de décoder chacune les ~3 000 fiches.
// Une panne de l'API sert la dernière copie au lieu de « momentanément indisponible ».
import { lireJson } from "./api";
import { memoPartage } from "./memoPartage";
import type { FicheInstantane, Instantane } from "./recherche";

const DUREE_MS = 60_000;

async function lire(): Promise<FicheInstantane[] | null> {
  // 10 s : le catalogue entier est long à produire, et `memoPartage` n'en lance qu'un à la fois.
  // Hors du cache de données de Next : l'instantané dépasse 2 Mo (`lib/api.ts`, `fetchHorsCache`) ;
  // `memoPartage` en garde déjà une copie par processus.
  const brut = await lireJson<Instantane>("instantane/", 10_000, true);
  return brut.version === 1 && Array.isArray(brut.fiches) ? brut.fiches : null;
}

/** Fiches de l'instantané ; la dernière copie valide si l'API échoue ; `null` sans aucune. */
export const lireInstantane = memoPartage(lire, DUREE_MS);
