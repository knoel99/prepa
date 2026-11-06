/**
 * Figures SVG des corrigés : URL publique même origine
 * `/figures/corriges/<slug source>/<nom>.svg`, relayée vers Django
 * (`/api/catalog/figures/corriges/…`, clé R2 `corriges/<slug>/figures/<nom>.svg`).
 * Mêmes motifs que `catalog.corriges` côté API.
 */

const SLUG = /^[a-z0-9]+(?:(?:[._]|-+)[a-z0-9]+)*$/;
const NOM = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

export const CSP_FIGURE = "default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:";
export const CACHE_FIGURE = "public, max-age=86400, stale-while-revalidate=604800";

/** Nom sans extension si `slug` et `fichier` (`<nom>.svg`) sont valides, sinon `null`. */
export function figureValide(slug: string, fichier: string): string | null {
  if (slug.length > 120 || !SLUG.test(slug)) return null;
  if (!fichier.endsWith(".svg")) return null;
  const nom = fichier.slice(0, -".svg".length);
  if (nom.length > 80 || !NOM.test(nom)) return null;
  return nom;
}

export function cheminApiFigure(slug: string, nom: string): string {
  return `/api/catalog/figures/corriges/${slug}/${nom}.svg`;
}
