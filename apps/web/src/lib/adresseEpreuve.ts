import { premierParam } from "./seo.ts";

/**
 * Ancienne adresse d'une épreuve commune : la fiche canonique a un autre slug.
 * L'API a déjà résolu la ligne. Le navigateur suit l'adresse simple.
 * ``doc``, ``vue=source`` et ``corrige`` restent (``variante``, ancien nom, aussi).
 * ``thread`` (fil de discussion) reste aussi.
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
  const corrige = premierParam(sp.corrige);
  const variante = premierParam(sp.variante);
  const fil = premierParam(sp.thread);
  if (doc) params.set("doc", doc);
  if (vue === "source") params.set("vue", "source");
  if (corrige) params.set("corrige", corrige);
  else if (variante) params.set("variante", variante);
  if (fil && /^[1-9][0-9]*$/.test(fil)) params.set("thread", fil);
  const serie = params.toString();
  return serie ? `/epreuves/${slugFiche}?${serie}` : `/epreuves/${slugFiche}`;
}
