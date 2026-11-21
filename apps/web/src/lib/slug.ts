/**
 * Slug d'épreuve : même motif que `catalog.corriges.MOTIF_SLUG` côté API (minuscules
 * et chiffres, séparés par `.`, `_` ou des tirets), au plus la longueur du `SlugField`.
 * Il entre tel quel dans une URL de l'API : jamais de « / » ni d'espace.
 */
const SLUG = /^[a-z0-9]+(?:(?:[._]|-+)[a-z0-9]+)*$/;

export const SLUG_MAX = 160;

export function slugValide(slug: string): boolean {
  return slug.length <= SLUG_MAX && SLUG.test(slug);
}
