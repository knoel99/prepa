// Lectures du catalogue par le serveur Next (composants serveur, sitemap, MCP).
// Le navigateur ne passe pas par ici : il lit `/api/catalog` à travers `src/proxy.ts`
// (`apiFiltres.ts`).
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

async function json<T>(chemin: string): Promise<T> {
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

export function listerEpreuves(params = new URLSearchParams()): Promise<Paginated<EpreuveList>> {
  const serie = params.toString();
  return json(`epreuves/${serie ? `?${serie}` : ""}`);
}

/** Accueil : effectifs par concours (`GET accueil/`). */
export function lireAccueil(): Promise<unknown> {
  return json("accueil/");
}

export function lireFacettes(concours: readonly string[], filiere: readonly string[]): Promise<FacettesBrutes> {
  return json(`epreuves/facettes/?${parametresFacettes(concours, filiere)}`);
}

export type Voisine = { slug: string; matiere: string; annee: number };

export function lireVoisines(slug: string): Promise<{ precedente: Voisine | null; suivante: Voisine | null }> {
  return json(fiche(slug, "voisines/"));
}

export const detailEpreuve = cache((slug: string): Promise<EpreuveDetail> => json(fiche(slug)));

/** Onglet « Prompt » : documents à joindre et prompts brut / guidé (même cache que la fiche). */
export const lirePrompt = cache((slug: string): Promise<PromptPublic> => json(fiche(slug, "prompt/")));

export function lireTexte(slug: string, adresse: AdresseTexte): Promise<string | null> {
  if (adresse.sorte === "fichier") return texte(fiche(slug, `${adresse.role}/markdown`));
  if (adresse.sorte === "variante") return texte(`documents/${adresse.cle}`, "text/markdown");
  return texte(fiche(slug, `texte/${adresse.mode}`), "text/markdown");
}

/** Lien same-origin vers un document du store. Le navigateur suit le 302 (fichier local ou URL signée). */
export function hrefDocument(cle: string): string {
  return `/api/catalog/documents/${cle}`;
}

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
