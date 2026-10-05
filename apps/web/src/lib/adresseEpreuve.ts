import { premierParam } from "./seo.ts";

/**
 * Ancienne adresse d'une épreuve commune : la fiche canonique a un autre slug.
 * L'API a déjà résolu la ligne. Le navigateur suit l'adresse simple.
 * ``doc``, ``vue=source``, ``variante`` et ``thread`` (fil de discussion) restent.
 */
export function hrefAliasEpreuve(
  slugUrl: string,
  slugFiche: string,
  sp: Record<string, string | string[] | undefined>,
): string | null {
  if (slugUrl === slugFiche) return null;
  const params = new URLSearchParams();
  const doc = premierParam(sp.doc);
  const vue = premierParam(sp.vue);
  const variante = premierParam(sp.variante);
  const fil = premierParam(sp.thread);
  if (doc) params.set("doc", doc);
  if (vue === "source") params.set("vue", "source");
  if (variante) params.set("variante", variante);
  if (fil && /^[1-9][0-9]*$/.test(fil)) params.set("thread", fil);
  const serie = params.toString();
  return serie ? `/epreuves/${slugFiche}?${serie}` : `/epreuves/${slugFiche}`;
}
