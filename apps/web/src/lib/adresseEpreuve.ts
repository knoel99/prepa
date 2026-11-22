import { premierParam } from "./seo.ts";

/**
 * Ancienne adresse d'une épreuve commune : la fiche canonique a un autre slug.
 * L'API a déjà résolu la ligne. Le navigateur suit l'adresse simple.
 * Le document, son mode, la vue source et la copie choisie suivent la redirection.
 */
export function hrefAliasEpreuve(
  slugUrl: string,
  slugFiche: string,
  sp: Record<string, string | string[] | undefined>,
): string | null {
  if (slugUrl === slugFiche) return null;
  const params = new URLSearchParams();
  const doc = premierParam(sp.doc);
  const mode = premierParam(sp.mode);
  const vue = premierParam(sp.vue);
  const corrige = premierParam(sp.corrige);
  if (doc) params.set("doc", doc);
  if (mode === "guide" || mode === "brut") params.set("mode", mode);
  if (vue === "source") params.set("vue", "source");
  if (corrige) params.set("corrige", corrige);
  const serie = params.toString();
  return serie ? `/epreuves/${slugFiche}?${serie}` : `/epreuves/${slugFiche}`;
}
