// Catalogue entier, lu côté serveur d'un seul appel (`GET /api/catalog/instantane/`,
// contrat v1, `apps/api/catalog/instantane.py`) avec revalidation `ETag` / `304` et
// stockage compact (`compactInstantane.ts`).
//
// Une seule copie décodée par processus (`memoPartage`), revalidée au plus chaque minute :
// si l'API répond `304 Not Modified`, la référence mémoire exacte est conservée (zéro
// réallocation, zéro invalidation des WeakMap de `recherche.ts`).
import { lireInstantaneHttp } from "./api.ts";
import { memoPartage } from "./memoPartage.ts";
import type { FicheInstantane } from "./recherche.ts";

const DUREE_MS = 60_000;

let dernierEtag: string | null = null;
let dernieresFiches: FicheInstantane[] | null = null;

async function lire(): Promise<FicheInstantane[] | null> {
  const res = await lireInstantaneHttp(dernierEtag, 10_000);
  if (res.inchange) {
    if (res.etag) dernierEtag = res.etag;
    return dernieresFiches;
  }
  if (res.fiches) {
    dernierEtag = res.etag;
    dernieresFiches = res.fiches;
  }
  return res.fiches;
}

/** Fiches de l'instantané ; la dernière copie valide si l'API échoue ; `null` sans aucune. */
export const lireInstantane = memoPartage(lire, DUREE_MS);
