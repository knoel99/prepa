/**
 * Sommaire d'un corrigé : les titres déjà rendus (`h2`, `h3`, `h4`), relevés
 * par `rendreCopie` (`htmlCopie.ts`) sur l'arbre de la copie. Le `id` est celui
 * du titre : aucun slug n'est recalculé, le volet ne fait que pointer vers ces ancres.
 */

export type EntreeSommaire = {
  /** `id` du titre, cible de l'ancre. */
  id: string;
  /** 2 partie, 3 question, 4 sous-question — le niveau rendu, pas un autre découpage. */
  niveau: 2 | 3 | 4;
  /** Texte affiché du titre, sans le MathML de KaTeX. */
  titre: string;
  /** HTML du titre, formules KaTeX comprises (absent sans formule). */
  titreHtml?: string;
};

export type NoeudSommaire = EntreeSommaire & {
  cle: string;
  enfants: NoeudSommaire[];
};

/** Arbre d'affichage : un titre se range sous le dernier titre de niveau supérieur. */
export function arborescence(entrees: readonly EntreeSommaire[]): NoeudSommaire[] {
  const racines: NoeudSommaire[] = [];
  const pile: NoeudSommaire[] = [];
  entrees.forEach((entree, index) => {
    const noeud: NoeudSommaire = { ...entree, cle: String(index), enfants: [] };
    while (pile.length > 0 && pile[pile.length - 1]!.niveau >= entree.niveau) pile.pop();
    const parent = pile[pile.length - 1];
    if (parent) parent.enfants.push(noeud);
    else racines.push(noeud);
    pile.push(noeud);
  });
  return racines;
}

/** Fragment d'URL vers l'`id` déjà rendu. */
export function hrefAncre(id: string): string {
  return `#${encodeURIComponent(id)}`;
}
