/**
 * Variantes que le site exclut déjà de l'index (`noindex`) : les robots n'ont pas à
 * les demander. Le catalogue n'indexe que catégorie × banque × filière × session
 * (`etatReferencable`) ; ses autres filtres, tris et affichages se combinent à
 * l'infini et coûtaient un rendu serveur par combinaison (nuit du 24 au 25 novembre
 * 2026 : 12,5 % de 404 et des milliers de variantes demandées par les robots).
 * Fiches : l'onglet Prompt, la vue source et le choix d'une copie (`corrige=`).
 */
export const VARIANTES_NON_INDEXEES = [
  "/epreuves?*matiere=",
  "/epreuves?*discipline=",
  "/epreuves?*q=",
  "/epreuves?*sort=",
  "/epreuves?*affichage=",
  "/epreuves?*corrige=",
  "/epreuves?*sujet=",
  "/epreuves?*rapport=",
  "/epreuves/*?*doc=prompt",
  "/epreuves/*?*vue=source",
  "/epreuves/*?*corrige=",
] as const;

/** Règle `Disallow` à la manière de Google : `*` = n'importe quelle suite, préfixe sinon. */
export function regleBloque(regle: string, chemin: string): boolean {
  const motif = regle.split("*").map((morceau) => morceau.replace(/[.+?^${}()|[\]\\]/g, "\\$&")).join(".*");
  return new RegExp(`^${motif}`).test(chemin);
}

export function cheminBloque(chemin: string): boolean {
  return VARIANTES_NON_INDEXEES.some((regle) => regleBloque(regle, chemin));
}
