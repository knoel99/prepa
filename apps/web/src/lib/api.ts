// Lectures du catalogue par le serveur Next (composants serveur, routes, sitemap, MCP).
// Le navigateur ne lit l'API que pour les PDF du store (`hrefDocument`, relayés par
// `src/proxy.ts`) ; la liste des épreuves vient de l'instantané (`instantane.ts`).
import { cache } from "react";
import type { AdresseTexte } from "./onglets";
import type { ApiError, EpreuveDetail } from "./types";
import { origineApi } from "./origine";
import type { PromptPublic } from "./promptPublic";
import { fetchAvecReprise } from "./reprise";
import { poserSecretFront } from "./secretFront";

// 8 s : une API qui redémarre refuse vite (ECONNREFUSED) ou ne répond plus ; attendre 20 s
// par appel laissait s'empiler les requêtes et leur mémoire (24 novembre 2026).
const DELAI_API_MS = 8_000;

export class ApiException extends Error {
  status: number;
  body: ApiError;

  constructor(status: number, body: ApiError) {
    super(body.detail ?? `Erreur HTTP ${status}`);
    this.status = status;
    this.body = body;
  }
}

/** Appel GET de `/api/catalog/<chemin>`, secret front posé, données en cache 60 s. */
function appeler(chemin: string, accept?: string): Promise<Response> {
  const entetes = new Headers();
  poserSecretFront(entetes);
  if (accept) entetes.set("Accept", accept);
  return fetchAvecReprise(
    `${origineApi()}/api/catalog/${chemin}`,
    { headers: entetes, next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
}

async function echec(r: Response): Promise<never> {
  let body: ApiError;
  try {
    body = await r.json();
  } catch {
    body = { detail: r.statusText };
  }
  throw new ApiException(r.status, body);
}

/** JSON de `/api/catalog/<chemin>` (secret front posé, cache 60 s). */
export async function lireJson<T>(chemin: string): Promise<T> {
  const r = await appeler(chemin);
  if (!r.ok) await echec(r);
  return r.json() as Promise<T>;
}

/** Texte d'un document ; `null` s'il n'existe pas ou s'il est vide. */
async function texte(chemin: string, accept?: string): Promise<string | null> {
  const r = await appeler(chemin, accept);
  if (r.status === 404) return null;
  if (!r.ok) await echec(r);
  const corps = await r.text();
  return corps.trim() ? corps : null;
}

const fiche = (slug: string, suite = "") => `epreuves/${encodeURIComponent(slug)}/${suite}`;

export const detailEpreuve = cache((slug: string): Promise<EpreuveDetail> => lireJson(fiche(slug)));

/** Onglet « Prompt » : documents à joindre et prompts brut / guidé (même cache que la fiche). */
export const lirePrompt = cache((slug: string): Promise<PromptPublic> => lireJson(fiche(slug, "prompt/")));

export function lireTexte(slug: string, adresse: AdresseTexte): Promise<string | null> {
  if (adresse.sorte === "fichier") return texte(fiche(slug, `${adresse.role}/markdown`));
  if (adresse.sorte === "variante") return texte(`documents/${adresse.cle}`, "text/markdown");
  return texte(fiche(slug, `texte/${adresse.mode}`), "text/markdown");
}

/** Lien same-origin vers un document du store. Le navigateur suit le 302 (fichier local ou URL signée). */
export function hrefDocument(cle: string): string {
  return `/api/catalog/documents/${cle}`;
}
