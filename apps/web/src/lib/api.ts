// Lectures du catalogue par le serveur Next (composants serveur, routes, sitemap, MCP).
// Le navigateur ne lit l'API que pour les PDF du store (`hrefDocument`, relayés par
// `src/proxy.ts`) ; la liste des épreuves vient de l'instantané (`instantane.ts`).
import { cache } from "react";
import type { AdresseTexte } from "./onglets";
import type { ApiError, EpreuveDetail } from "./types";
import { origineApi } from "./origine";
import type { PromptPublic } from "./promptPublic";
import { creerDisjoncteur } from "./disjoncteur";
import { fetchAvecReprise } from "./reprise";
import { poserSecretFront } from "./secretFront";

// 3 s et 2 tentatives : pendant un redéploiement de l'API, ses appels restent bloqués.
// À 8 s × 3 tentatives (plusieurs appels par page), les requêtes des robots
// s'empilaient jusqu'à ce que Render refuse toute connexion au front, sonde
// /healthz comprise (502 à 22:17, 22:51 et 23:02 UTC le 24 novembre 2026, à
// chaque bascule de l'API). Une donnée déjà en cache reste servie ; les autres
// pages répondent vite une erreur au lieu de bloquer le serveur.
const DELAI_API_MS = 3_000;
const TENTATIVES_API = 2;

export class ApiException extends Error {
  status: number;
  body: ApiError;

  constructor(status: number, body: ApiError) {
    super(body.detail ?? `Erreur HTTP ${status}`);
    this.status = status;
    this.body = body;
  }
}

// Un par processus : pendant une bascule de l'API, les pages jamais vues échouent tout de
// suite au lieu d'attendre deux délais de 3 s chacune (`lib/disjoncteur.ts`).
const disjoncteur = creerDisjoncteur({ noter: (message) => console.warn(`[disjoncteur] ${message}`) });

/**
 * `fetch` d'origine, hors du cache de données de Next (que Next garde sur sa version
 * patchée). Pour une réponse de plus de 2 Mo : Next refuse de l'écrire dans son cache,
 * mais continue de servir l'entrée plus ancienne et plus petite qu'il y a gardée
 * (conservée d'un build Render à l'autre). L'instantané est resté bloqué ainsi à
 * 4 018 fiches alors que l'API en servait 4 942 (25 novembre 2026).
 */
function fetchHorsCache(entree: string, init?: RequestInit): Promise<Response> {
  const patche = globalThis.fetch as typeof fetch & { _nextOriginalFetch?: typeof fetch };
  return (patche._nextOriginalFetch ?? patche)(entree, init);
}

/**
 * Appel GET de `/api/catalog/<chemin>`, secret front posé, données en cache 60 s ;
 * `horsCache` : sans le cache de données de Next (réponses de plus de 2 Mo).
 */
function appeler(chemin: string, accept?: string, delaiMs = DELAI_API_MS, horsCache = false): Promise<Response> {
  const entetes = new Headers();
  poserSecretFront(entetes);
  if (accept) entetes.set("Accept", accept);
  const url = `${origineApi()}/api/catalog/${chemin}`;
  const init = horsCache ? { headers: entetes } : { headers: entetes, next: { revalidate: 60 } };
  const faire = horsCache ? fetchHorsCache : fetch;
  return disjoncteur.appeler((coupe) =>
    coupe
      ? faire(url, { ...init, signal: coupe })
      : fetchAvecReprise(url, init, { delaiMs, tentatives: TENTATIVES_API, fetchImpl: faire }),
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

/** JSON de `/api/catalog/<chemin>` (secret front posé, cache 60 s sauf `horsCache`). */
export async function lireJson<T>(chemin: string, delaiMs?: number, horsCache = false): Promise<T> {
  const r = await appeler(chemin, undefined, delaiMs, horsCache);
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
