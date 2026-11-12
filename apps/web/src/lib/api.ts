import { cache } from "react";
import type {
  ApiError,
  CompteursDiscussions,
  DiscussionFil,
  DiscussionMessage,
  EpreuveDetail,
  EpreuveList,
  Paginated,
} from "./types";
import { origineApi } from "./origine";
import type { PromptPublic } from "./promptPublic";
import { fetchAvecReprise } from "./reprise";
import { poserSecretFront } from "./secretFront";

const DELAI_API_MS = 20_000;

function entetesCatalogue(): Headers {
  const entetes = new Headers();
  poserSecretFront(entetes);
  return entetes;
}

function baseUrl(): string {
  if (typeof window !== "undefined") return "/api";
  return `${origineApi()}/api`;
}

class ApiException extends Error {
  status: number;
  body: ApiError;

  constructor(status: number, body: ApiError) {
    super(body.detail ?? `Erreur HTTP ${status}`);
    this.status = status;
    this.body = body;
  }
}

async function parseJson<T>(r: Response): Promise<T> {
  if (!r.ok) {
    let body: ApiError = {};
    try {
      body = await r.json();
    } catch {
      body = { detail: r.statusText };
    }
    throw new ApiException(r.status, body);
  }
  if (r.status === 204) return undefined as T;
  return r.json() as Promise<T>;
}

function qs(params: Record<string, string | number | undefined>): string {
  const sp = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v !== undefined && v !== "") sp.set(k, String(v));
  }
  const s = sp.toString();
  return s ? `?${s}` : "";
}

// --- Catalogue (lecture seule, en-tête posé côté serveur) ---------------------

export async function listerEpreuves(
  filtres: Record<string, string | number | undefined> = {},
): Promise<Paginated<EpreuveList>> {
  const r = await fetchAvecReprise(`${baseUrl()}/catalog/epreuves/${qs(filtres)}`, {
    headers: entetesCatalogue(),
    next: { revalidate: 60 },
  }, { delaiMs: DELAI_API_MS });
  return parseJson(r);
}

/** Toutes les pages d'un filtre à valeur unique. Sert aux voisines d'une fiche. */
export async function listerEpreuvesToutes(
  filtres: Record<string, string | undefined> = {},
): Promise<EpreuveList[]> {
  const epreuves: EpreuveList[] = [];
  for (let page = 1; page <= 50; page += 1) {
    const data = await listerEpreuves({ ...filtres, ...(page > 1 ? { page } : {}) });
    epreuves.push(...data.results);
    if (!data.next || data.results.length === 0) break;
  }
  return epreuves;
}

/** Catalogue sans filtre, pages suivies — sert à dériver les options de /epreuves. */
export async function listerCatalogueComplet(): Promise<{
  epreuves: EpreuveList[];
  count: number;
}> {
  const epreuves: EpreuveList[] = [];
  let count = 0;
  for (let page = 1; page <= 50; page += 1) {
    const data = await listerEpreuves(page > 1 ? { page } : {});
    count = data.count;
    epreuves.push(...data.results);
    if (!data.next || epreuves.length >= data.count || data.results.length === 0) break;
  }
  return { epreuves, count };
}

/** Validations actives, sans cache : le badge suit l'annulation. */
export async function lireValidations(
  slug: string,
): Promise<{ copie_id: number; validee_le: string }[]> {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/epreuves/${encodeURIComponent(slug)}/validations/`,
    {
      headers: entetesCatalogue(),
      cache: "no-store",
    },
    { delaiMs: DELAI_API_MS },
  );
  const corps = await parseJson<{ copies: { copie_id: number; validee_le: string }[] }>(r);
  return corps.copies;
}

export const detailEpreuve = cache(async (slug: string): Promise<EpreuveDetail> => {
  const r = await fetchAvecReprise(`${baseUrl()}/catalog/epreuves/${slug}/`, {
    headers: entetesCatalogue(),
    next: { revalidate: 60 },
  }, { delaiMs: DELAI_API_MS });
  return parseJson(r);
});

// --- Discussions (lecture publique, contenu vivant : jamais de cache) ----------
// Les écritures passent par les Server Actions (app/epreuves/[slug]/actionsDiscussions.ts),
// qui ajoutent le jeton du compte lu dans le cookie scellé.

const DISCUSSIONS = "catalog/discussions";

async function lireDiscussions<T>(chemin: string): Promise<T> {
  const r = await fetchAvecReprise(`${baseUrl()}/${DISCUSSIONS}/${chemin}`, {
    headers: entetesCatalogue(),
    cache: "no-store",
  }, { delaiMs: DELAI_API_MS });
  return parseJson(r);
}

/**
 * Fils visibles d'une épreuve, le plus actif d'abord (première page : 100 fils).
 * `cache` : l'onglet (compteur) et la liste partagent un seul appel par rendu.
 */
export const listerFils = cache(async (
  slug: string,
  ancreQuestion?: string | null,
): Promise<Paginated<DiscussionFil>> => {
  const query = ancreQuestion ? `?ancre_question=${encodeURIComponent(ancreQuestion)}` : "";
  return lireDiscussions(`epreuves/${encodeURIComponent(slug)}/${query}`);
});

export async function detailFil(id: number): Promise<DiscussionFil> {
  return lireDiscussions(`fils/${id}/`);
}

/** Messages visibles d'un fil, du plus ancien au plus récent, pages suivies (plafond 20). */
export async function listerMessages(id: number): Promise<DiscussionMessage[]> {
  const messages: DiscussionMessage[] = [];
  for (let page = 1; page <= 20; page += 1) {
    const data = await lireDiscussions<Paginated<DiscussionMessage>>(
      `fils/${id}/messages/${page > 1 ? `?page=${page}` : ""}`,
    );
    messages.push(...data.results);
    if (!data.next || data.results.length === 0) break;
  }
  return messages;
}

/** Nombre de fils visibles par épreuve, pour la colonne de l'accueil. */
export async function compteursDiscussions(): Promise<CompteursDiscussions> {
  return lireDiscussions("compteurs/");
}

/** Lien same-origin vers un PDF du store. Le navigateur suit le 302 (fichier local ou URL signée). */
export function hrefDocument(cle: string): string {
  return `/api/catalog/documents/${cle}`;
}

export type RoleMarkdown = "sujet" | "rapport" | "copie";

export const lireMarkdownFiche = cache(async (slug: string, role: RoleMarkdown): Promise<string | null> => {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/epreuves/${encodeURIComponent(slug)}/${role}/markdown`,
    { headers: entetesCatalogue(), next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
  if (r.status === 404) return null;
  if (!r.ok) {
    let body: ApiError = {};
    try {
      body = await r.json();
    } catch {
      body = { detail: r.statusText };
    }
    throw new ApiException(r.status, body);
  }
  return r.text();
});

export { ApiException };

/** Onglet « Prompt » : documents à joindre et prompts brut / guidé (même cache que la fiche). */
export const lirePrompt = cache(async (slug: string): Promise<PromptPublic> => {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/epreuves/${encodeURIComponent(slug)}/prompt/`,
    { headers: entetesCatalogue(), next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
  return parseJson(r);
});
