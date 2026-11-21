import { cache } from "react";
import {
  concoursEffectifs,
  optionsDepuisFacettes,
  parametresCatalogue,
  parametresFacettes,
  type EtatFiltres,
  type FacettesBrutes,
  type OptionsFiltres,
} from "./filtres";
import type { AdresseTexte } from "./onglets";
import type { ApiError, EpreuveDetail, EpreuveList, Paginated } from "./types";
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

/** Accueil : effectifs par concours (`GET accueil/`). */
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
};

const FACETTES_VIDES: OptionsFiltres = {
  concours: [],
  filieres: [],
  matieres: [],
  annees: [],
  avecCorrige: false,
};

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
    if (!facettes) return { horsLigne: true, fenetre: null, facettes: FACETTES_VIDES };
    return {
      horsLigne: false,
      fenetre: { count: 0, next: null, previous: null, results: [] },
      facettes: optionsDepuisFacettes(facettes),
    };
  }
  const fenetrePromesse = listerEpreuves(params).catch((error: unknown) => {
    if (error instanceof ApiException && error.status === 404) {
      return { count: 0, next: null, previous: null, results: [] as EpreuveList[] };
    }
    return null;
  });
  const [fenetre, facettes] = await Promise.all([fenetrePromesse, facettesPromesse]);
  if (!fenetre || !facettes) return { horsLigne: true, fenetre: null, facettes: FACETTES_VIDES };
  return { horsLigne: false, fenetre, facettes: optionsDepuisFacettes(facettes) };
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

export const detailEpreuve = cache(async (slug: string): Promise<EpreuveDetail> => {
  const r = await fetchAvecReprise(`${baseUrl()}/catalog/epreuves/${slug}/`, {
    headers: entetesCatalogue(),
    next: { revalidate: 60 },
  }, { delaiMs: DELAI_API_MS });
  return parseJson(r);
});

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
