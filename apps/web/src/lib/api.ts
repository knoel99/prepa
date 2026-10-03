import { cache } from "react";
import type { ApiError, DocumentMarkdown, EpreuveDetail, EpreuveList, Paginated } from "./types";

function baseUrl(): string {
  if (typeof window !== "undefined") return "/api";
  const origin = process.env.API_ORIGIN ?? "http://127.0.0.1:8000";
  return `${origin}/api`;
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

export const detailEpreuve = cache(async (slug: string): Promise<EpreuveDetail> => {
  const r = await fetch(`${baseUrl()}/catalog/epreuves/${slug}/`, {
    next: { revalidate: 60 },
  });
  return parseJson(r);
});

async function documentMarkdown(
  slug: string,
  type: "sujet" | "rapport",
): Promise<DocumentMarkdown | null> {
  const r = await fetch(`${baseUrl()}/catalog/epreuves/${slug}/${type}/markdown`, {
    next: { revalidate: 300 },
  });
  if (r.status === 404) return null;
  return parseJson(r);
}

/** Source Markdown/LaTeX du sujet (null si non ingérée — repli PDF côté page). */
export function sujetMarkdown(slug: string): Promise<DocumentMarkdown | null> {
  return documentMarkdown(slug, "sujet");
}

/** Source Markdown/LaTeX du rapport de jury (null si non ingérée). */
export function rapportMarkdown(slug: string): Promise<DocumentMarkdown | null> {
  return documentMarkdown(slug, "rapport");
}

export { ApiException };
