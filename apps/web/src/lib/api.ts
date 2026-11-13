import { cache } from "react";
import {
  concoursEffectifs,
  optionsDepuisFacettes,
  parametresCatalogue,
  type EtatFiltres,
  type FacettesBrutes,
  type OptionsFiltres,
} from "./filtres";
import type { AdresseTexte } from "./onglets";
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

function qs(params: URLSearchParams | Record<string, string | number | undefined>): string {
  if (params instanceof URLSearchParams) {
    const serie = params.toString();
    return serie ? `?${serie}` : "";
  }
  const sp = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v !== undefined && v !== "") sp.set(k, String(v));
  }
  const s = sp.toString();
  return s ? `?${s}` : "";
}

// --- Catalogue (lecture seule, en-tête posé côté serveur) ---------------------

export async function listerEpreuves(
  filtres: URLSearchParams | Record<string, string | number | undefined> = {},
): Promise<Paginated<EpreuveList>> {
  const r = await fetchAvecReprise(`${baseUrl()}/catalog/epreuves/${qs(filtres)}`, {
    headers: entetesCatalogue(),
    next: { revalidate: 60 },
  }, { delaiMs: DELAI_API_MS });
  return parseJson(r);
}

/** Accueil : concours classés par vues et fiches les plus vues (`GET accueil/`). */
export async function lireAccueil(): Promise<unknown> {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/accueil/`,
    { headers: entetesCatalogue(), next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
  return parseJson(r);
}

export type Voisine = { slug: string; matiere: string; annee: number };

export type PageCatalogue = {
  horsLigne: boolean;
  /** Null seulement si l'appel a échoué. Vide si les années sont illisibles. */
  fenetre: Paginated<EpreuveList> | null;
  facettes: OptionsFiltres;
  fils: CompteursDiscussions;
};

const FACETTES_VIDES: OptionsFiltres = {
  concours: [],
  filieres: [],
  matieres: [],
  annees: [],
  avecCorrige: false,
};

function parametresFacettes(concours: readonly string[], filiere: readonly string[]): URLSearchParams {
  const params = new URLSearchParams();
  for (const valeur of concours) params.append("concours", valeur);
  for (const valeur of filiere) params.append("filiere", valeur);
  return params;
}

export async function lireFacettes(
  concours: readonly string[],
  filiere: readonly string[],
): Promise<FacettesBrutes> {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/epreuves/facettes/${qs(parametresFacettes(concours, filiere))}`,
    { headers: entetesCatalogue(), next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
  return parseJson(r);
}

export async function lirePageCatalogue(etat: EtatFiltres, page: number): Promise<PageCatalogue> {
  const params = parametresCatalogue(etat, page);
  // La famille réduit le menu Filière comme le ferait le choix de ses banques.
  const facettesPromesse = lireFacettes(concoursEffectifs(etat), etat.filiere).catch(() => null);
  if (params === null) {
    const facettes = await facettesPromesse;
    if (!facettes) return { horsLigne: true, fenetre: null, facettes: FACETTES_VIDES, fils: {} };
    return {
      horsLigne: false,
      fenetre: { count: 0, next: null, previous: null, results: [] },
      facettes: optionsDepuisFacettes(facettes),
      fils: {},
    };
  }
  const fenetrePromesse = listerEpreuves(params).catch((error: unknown) => {
    if (error instanceof ApiException && error.status === 404) {
      return { count: 0, next: null, previous: null, results: [] as EpreuveList[] };
    }
    return null;
  });
  const [fenetre, facettes] = await Promise.all([fenetrePromesse, facettesPromesse]);
  if (!fenetre || !facettes) return { horsLigne: true, fenetre: null, facettes: FACETTES_VIDES, fils: {} };
  const tous = fenetre.results.length === 0 ? {} : await compteursDiscussions().catch(() => ({}));
  const fils: CompteursDiscussions = {};
  for (const ep of fenetre.results) {
    const nb = tous[ep.slug];
    if (nb) fils[ep.slug] = nb;
  }
  return { horsLigne: false, fenetre, facettes: optionsDepuisFacettes(facettes), fils };
}

export async function lireVoisines(slug: string): Promise<{
  precedente: Voisine | null;
  suivante: Voisine | null;
}> {
  const r = await fetchAvecReprise(
    `${baseUrl()}/catalog/epreuves/${encodeURIComponent(slug)}/voisines/`,
    { headers: entetesCatalogue(), next: { revalidate: 60 } },
    { delaiMs: DELAI_API_MS },
  );
  return parseJson(r);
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

async function lireTexteHttp(url: string): Promise<string | null> {
  const entetes = entetesCatalogue();
  entetes.set("Accept", "text/markdown");
  const r = await fetchAvecReprise(
    url,
    { headers: entetes, next: { revalidate: 60 } },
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
  const texte = await r.text();
  return texte.trim() ? texte : null;
}

export async function lireTexte(slug: string, adresse: AdresseTexte): Promise<string | null> {
  if (adresse.sorte === "fichier") return lireMarkdownFiche(slug, adresse.role);
  if (adresse.sorte === "variante") {
    return lireTexteHttp(`${baseUrl()}/catalog/documents/${adresse.cle}`);
  }
  const segment = adresse.sorte === "mode" ? adresse.mode : `copie-${adresse.id}`;
  return lireTexteHttp(
    `${baseUrl()}/catalog/epreuves/${encodeURIComponent(slug)}/texte/${encodeURIComponent(segment)}`,
  );
}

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
