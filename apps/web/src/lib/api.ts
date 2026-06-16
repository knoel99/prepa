import type {
  ApiError,
  Conversation,
  EpreuveDetail,
  EpreuveList,
  MonPlan,
  Offre,
  Paginated,
  UserMe,
} from "./types";
import { headersCsrf } from "./auth";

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

// --- Catalogue (public) -------------------------------------------------------

export async function listerEpreuves(
  filtres: Record<string, string | number | undefined> = {},
): Promise<Paginated<EpreuveList>> {
  const r = await fetch(`${baseUrl()}/catalogue/epreuves/${qs(filtres)}`, {
    next: { revalidate: 60 },
  });
  return parseJson(r);
}

export async function detailEpreuve(slug: string): Promise<EpreuveDetail> {
  const r = await fetch(`${baseUrl()}/catalogue/epreuves/${slug}/`, {
    next: { revalidate: 60 },
  });
  return parseJson(r);
}

// --- Auth (session + CSRF) ----------------------------------------------------

export async function me(): Promise<UserMe | null> {
  const r = await fetch(`${baseUrl()}/auth/me/`, { credentials: "include" });
  if (r.status === 403 || r.status === 401) return null;
  return parseJson(r);
}

export async function inscrire(data: {
  username: string;
  password: string;
  email?: string;
  filiere?: string;
}): Promise<UserMe> {
  const r = await fetch(`${baseUrl()}/auth/register/`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json", ...headersCsrf() },
    body: JSON.stringify(data),
  });
  return parseJson(r);
}

export async function connecter(data: {
  username: string;
  password: string;
}): Promise<UserMe> {
  const r = await fetch(`${baseUrl()}/auth/login/`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json", ...headersCsrf() },
    body: JSON.stringify(data),
  });
  return parseJson(r);
}

export async function deconnecter(): Promise<void> {
  const r = await fetch(`${baseUrl()}/auth/logout/`, {
    method: "POST",
    credentials: "include",
    headers: headersCsrf(),
  });
  await parseJson(r);
}

/** Amorce le cookie csrftoken (appel avant tout POST). */
export async function amorcerCsrf(): Promise<void> {
  await fetch(`${baseUrl()}/auth/me/`, { credentials: "include" });
}

// --- Billing ------------------------------------------------------------------

export async function listerOffres(): Promise<Offre[]> {
  const r = await fetch(`${baseUrl()}/billing/offres/`, { next: { revalidate: 300 } });
  return parseJson(r);
}

export async function monPlan(): Promise<MonPlan> {
  const r = await fetch(`${baseUrl()}/billing/mon-plan/`, { credentials: "include" });
  return parseJson(r);
}

export async function ouvrirCheckout(offre: string): Promise<{ url: string }> {
  const r = await fetch(`${baseUrl()}/billing/checkout/`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json", ...headersCsrf() },
    body: JSON.stringify({ offre }),
  });
  return parseJson(r);
}

// --- Tuteur -------------------------------------------------------------------

export async function listerConversations(): Promise<Conversation[]> {
  const r = await fetch(`${baseUrl()}/tutor/conversations/`, { credentials: "include" });
  const data = await parseJson<Paginated<Conversation> | Conversation[]>(r);
  return Array.isArray(data) ? data : data.results;
}

export async function creerConversation(data: {
  titre?: string;
  epreuve?: string;
}): Promise<Conversation> {
  const r = await fetch(`${baseUrl()}/tutor/conversations/`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json", ...headersCsrf() },
    body: JSON.stringify(data),
  });
  return parseJson(r);
}

export async function detailConversation(id: number): Promise<Conversation> {
  const r = await fetch(`${baseUrl()}/tutor/conversations/${id}/`, {
    credentials: "include",
  });
  return parseJson(r);
}

export { ApiException };