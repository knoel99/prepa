// Lectures du catalogue par le serveur web (pages, routes, sitemap, MCP).
// Utilise `node:http` / `node:https` natif (`httpClient.ts`) plutôt que `fetch`/`undici`,
// et un cache LRU mémoire strictement borné (zéro cache disque illimité).
import type { AdresseTexte } from "./onglets.ts";
import type { ApiError, EpreuveDetail } from "./types.ts";
import { origineApi } from "./origine.ts";
import type { PromptPublic } from "./promptPublic.ts";
import { creerDisjoncteur } from "./disjoncteur.ts";
import { statutAReprendre } from "./reprise.ts";
import { poserSecretFront } from "./secretFront.ts";
import { CacheLru, ouvrirFluxHttp, requeteHttp, type ReponseHttp } from "../serveur/httpClient.ts";
import { lireInstantaneStream } from "../serveur/compactInstantane.ts";
import type { FicheInstantane } from "./recherche.ts";

const DELAI_API_MS = 3_000;
const TENTATIVES_API = 2;
const DELAIS_REPRISE_MS = [150, 400];
const DUREE_CACHE_MS = 60_000;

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

// Cache LRU borné : au plus 16 entrées et 256 Kio en RAM, TTL 60 s (n'épingle pas les gros documents).
const cacheLectures = new CacheLru<unknown>(16, 256 * 1024);

function pause(ms: number): Promise<void> {
  return new Promise((resoudre) => setTimeout(resoudre, ms));
}

function entetesApi(accept?: string, extra?: Record<string, string>): Record<string, string> {
  const entetes: Record<string, string> = { ...(extra ?? {}) };
  poserSecretFront(entetes);
  if (accept) entetes.Accept = accept;
  return entetes;
}

async function requeteAvecReprise(
  url: string,
  headers: Record<string, string>,
  delaiMs: number,
  tentatives: number,
  signal?: AbortSignal,
): Promise<ReponseHttp> {
  let derniere: unknown;
  for (let essai = 0; essai < tentatives; essai += 1) {
    const dernier = essai === tentatives - 1;
    const h = essai === 0 ? headers : { ...headers, "x-bellecopie-tentative": String(essai + 1) };
    try {
      const rep = await requeteHttp(url, { headers: h, delaiMs, signal });
      if (!statutAReprendre(rep.status) || dernier) return rep;
    } catch (err) {
      derniere = err;
      if (dernier || signal?.aborted) throw err;
    }
    await pause(DELAIS_REPRISE_MS[Math.min(essai, DELAIS_REPRISE_MS.length - 1)] ?? 400);
  }
  throw derniere instanceof Error ? derniere : new Error("appel interrompu");
}

async function appeler(chemin: string, accept?: string, delaiMs = DELAI_API_MS): Promise<ReponseHttp> {
  const url = `${origineApi()}/api/catalog/${chemin}`;
  const headers = entetesApi(accept);
  const res = await disjoncteur.appeler(async (coupe) => {
    const rep = coupe
      ? await requeteHttp(url, { headers, signal: coupe })
      : await requeteAvecReprise(url, headers, delaiMs, TENTATIVES_API);
    return rep as unknown as Response;
  });
  return res as unknown as ReponseHttp;
}

function leverEchec(rep: ReponseHttp): never {
  let body: ApiError;
  try {
    body = JSON.parse(rep.corps.toString("utf8")) as ApiError;
  } catch {
    body = { detail: `Erreur HTTP ${rep.status}` };
  }
  throw new ApiException(rep.status, body);
}

/** JSON de `/api/catalog/<chemin>` (secret front posé, cache LRU 60 s sauf `horsCache`). */
export async function lireJson<T>(chemin: string, delaiMs?: number, horsCache = false): Promise<T> {
  let poidsEstime = 512;
  const charger = async (): Promise<T> => {
    const rep = await appeler(chemin, "application/json", delaiMs);
    if (rep.status < 200 || rep.status >= 300) leverEchec(rep);
    poidsEstime = Math.max(512, rep.corps.length * 4);
    return JSON.parse(rep.corps.toString("utf8")) as T;
  };
  if (horsCache) return charger();
  return cacheLectures.obtenir(`json:${chemin}`, DUREE_CACHE_MS, charger, () => poidsEstime) as Promise<T>;
}

type ResultatInstantaneHttp =
  | { status: number; inchange: true; etag: string | null }
  | { status: number; inchange: false; fiches: FicheInstantane[] | null; etag: string | null };

/**
 * Lit l'instantané du catalogue en streaming compact, avec revalidation `ETag` / `304`.
 * En cas de `304 Not Modified`, ne télécharge et ne décode rien.
 */
export async function lireInstantaneHttp(
  etagPrecedent: string | null,
  delaiMs = 10_000,
): Promise<ResultatInstantaneHttp> {
  const url = `${origineApi()}/api/catalog/instantane/`;
  const headers = entetesApi("application/json", etagPrecedent ? { "If-None-Match": etagPrecedent } : undefined);

  const lireUneFois = async (signal?: AbortSignal): Promise<ResultatInstantaneHttp> => {
    const rep = await ouvrirFluxHttp(url, { headers, delaiMs, signal });
    const etag = typeof rep.headers.etag === "string" ? rep.headers.etag : etagPrecedent;
    if (rep.status === 304) {
      rep.flux.resume();
      return { status: 304, inchange: true, etag };
    }
    if (rep.status < 200 || rep.status >= 300) {
      rep.flux.resume();
      throw new ApiException(rep.status, { detail: `Erreur HTTP ${rep.status}` });
    }
    const fiches = await lireInstantaneStream(rep.flux);
    return { status: rep.status, inchange: false, fiches, etag };
  };

  const res = await disjoncteur.appeler(async (coupe) => {
    if (coupe) return (await lireUneFois(coupe)) as unknown as Response;
    let derniere: unknown;
    for (let essai = 0; essai < TENTATIVES_API; essai += 1) {
      try {
        return (await lireUneFois()) as unknown as Response;
      } catch (err) {
        derniere = err;
        if (err instanceof ApiException && !statutAReprendre(err.status)) throw err;
        if (essai === TENTATIVES_API - 1) throw err;
        await pause(DELAIS_REPRISE_MS[essai] ?? 400);
      }
    }
    throw derniere instanceof Error ? derniere : new Error("lecture instantané échouée");
  });
  return res as unknown as ResultatInstantaneHttp;
}

/** Texte d'un document ; `null` s'il n'existe pas ou s'il est vide. */
async function texte(chemin: string, accept?: string): Promise<string | null> {
  return cacheLectures.obtenir(
    `txt:${chemin}`,
    DUREE_CACHE_MS,
    async () => {
      const rep = await appeler(chemin, accept);
      if (rep.status === 404) return null;
      if (rep.status < 200 || rep.status >= 300) leverEchec(rep);
      const corps = rep.corps.toString("utf8");
      return corps.trim() ? corps : null;
    },
    (v) => (typeof v === "string" ? v.length * 2 : 64),
  ) as Promise<string | null>;
}

const fiche = (slug: string, suite = "") => `epreuves/${encodeURIComponent(slug)}/${suite}`;

export function detailEpreuve(slug: string): Promise<EpreuveDetail> {
  return lireJson<EpreuveDetail>(fiche(slug));
}

/** Onglet « Prompt » : documents à joindre et prompts brut / guidé (même cache que la fiche). */
export function lirePrompt(slug: string): Promise<PromptPublic> {
  return lireJson<PromptPublic>(fiche(slug, "prompt/"));
}

export function lireTexte(slug: string, adresse: AdresseTexte): Promise<string | null> {
  if (adresse.sorte === "fichier") return texte(fiche(slug, `${adresse.role}/markdown`));
  if (adresse.sorte === "variante") return texte(`documents/${adresse.cle}`, "text/markdown");
  return texte(fiche(slug, `texte/${adresse.mode}`), "text/markdown");
}

/** Lien same-origin vers un document du store. Le navigateur suit le 302 (fichier local ou URL signée). */
export function hrefDocument(cle: string): string {
  return `/api/catalog/documents/${cle}`;
}

export function viderCacheApi(): void {
  cacheLectures.vider();
}
