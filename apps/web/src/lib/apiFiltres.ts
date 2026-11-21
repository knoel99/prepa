import { parametresCatalogue, parametresFacettes, type EtatFiltres, type FacettesBrutes } from "./filtres";
import { fetchAvecReprise } from "./reprise";

async function lire<T>(chemin: string, params: URLSearchParams, signal: AbortSignal): Promise<T> {
  const reponse = await fetchAvecReprise(`/api/catalog/epreuves/${chemin}?${params}`, { signal }, { delaiMs: 8_000 });
  if (!reponse.ok) throw new Error(`Catalogue indisponible (${reponse.status}).`);
  return reponse.json() as Promise<T>;
}

export function lireFacettes(concours: string[], filieres: string[], signal: AbortSignal): Promise<FacettesBrutes> {
  return lire("facettes/", parametresFacettes(concours, filieres), signal);
}

export async function compterEpreuves(etat: EtatFiltres, signal: AbortSignal): Promise<number> {
  const params = parametresCatalogue(etat, 1);
  if (!params) return 0;
  params.set("compte", "1");
  const { count } = await lire<{ count: number }>("", params, signal);
  return count;
}
