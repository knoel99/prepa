import { cache } from "react";
import type { ApiError, EpreuveDetail, EpreuveList, Paginated } from "./types";
import { origineApi } from "./origine";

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

// --- Catalogue (public, lecture seule) -----------------------------------------

export async function listerEpreuves(
  filtres: Record<string, string | number | undefined> = {},
): Promise<Paginated<EpreuveList>> {
  const r = await fetch(`${baseUrl()}/catalog/epreuves/${qs(filtres)}`, {
    next: { revalidate: 60 },
  });
  return parseJson(r);
}

/** Catalogue sans filtre, pages suivies — sert à dériver les options de l'accueil. */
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

export const detailEpreuve = cache(async (slug: string): Promise<EpreuveDetail> => {
  const r = await fetch(`${baseUrl()}/catalog/epreuves/${slug}/`, {
    next: { revalidate: 60 },
  });
  return parseJson(r);
});

/** Lien same-origin vers un PDF du store. Le navigateur suit le 302 (fichier local ou URL signée). */
export function hrefDocument(cle: string): string {
  return `/api/catalog/documents/${cle}`;
}

/** Texte Markdown d'une clé du store. Null si la clé n'existe pas ou ne se lit pas. */
export async function markdownStocke(cle: string): Promise<string | null> {
  let r: Response;
  try {
    r = await fetch(`${baseUrl()}/catalog/documents/${cle}?format=json`, {
      next: { revalidate: 60 },
    });
  } catch {
    return null;
  }
  if (!r.ok) return null;
  try {
    const data = (await r.json()) as { contenu?: unknown };
    return typeof data.contenu === "string" && data.contenu.trim() ? data.contenu : null;
  } catch {
    return null;
  }
}

/**
 * Le drapeau annonce un `.md` ou un `.markdown`. On ne lit le second que si le
 * premier n'a pas de texte : un fichier absent ne produit pas de document.
 */
export async function markdownStockeOuVariante(
  cleMd: string,
  present: boolean,
): Promise<string | null> {
  if (!present) return null;
  const texte = await markdownStocke(cleMd);
  if (texte !== null) return texte;
  if (!cleMd.endsWith(".md")) return null;
  return markdownStocke(`${cleMd.slice(0, -3)}.markdown`);
}

export { ApiException };
