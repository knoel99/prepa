/**
 * Sommaire d'une copie commentée (issue #157).
 *
 * Les entrées sont les titres déjà rendus (`h2`, `h3`, `h4`) : le `id`
 * est celui posé par `htmlCopie` (le même que `data-ancre` sur le bloc).
 * Aucun slug n'est recalculé. Le volet ne fait que pointer vers ces ancres.
 * Le libellé ignore le lien « Commenter » et le MathML de KaTeX.
 */

export type EntreeSommaire = {
  /** `id` du titre, cible de l'ancre. */
  id: string;
  /** 2 partie, 3 question, 4 sous-question — le niveau rendu, pas un autre découpage. */
  niveau: 2 | 3 | 4;
  titre: string;
};

export type NoeudSommaire = EntreeSommaire & {
  cle: string;
  enfants: NoeudSommaire[];
};

const ENTETE = /<(h[234])\b([^>]*)>([\s\S]*?)<\/\1>/gi;

function decoder(texte: string): string {
  return texte
    .replace(/&#x([0-9a-f]+);/gi, (_, hex: string) => String.fromCodePoint(Number.parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, dec: string) => String.fromCodePoint(Number(dec)))
    .replace(/&nbsp;/g, " ")
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&amp;/g, "&");
}

function attribut(attrs: string, nom: string): string {
  const trouve = new RegExp(`(?:^|\\s)${nom}="([^"]*)"`, "i").exec(attrs);
  return trouve ? decoder(trouve[1] ?? "") : "";
}

/** Fin du `<span>` ouvert à `debut` (balises span imbriquées comprises). */
function finSpan(html: string, debut: number): number {
  const re = /<\/?span\b[^>]*>/gi;
  re.lastIndex = debut;
  let profondeur = 0;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    profondeur += m[0].startsWith("</") ? -1 : 1;
    if (profondeur === 0) return m.index + m[0].length;
  }
  return html.length;
}

/** Remplace chaque formule KaTeX par sa source TeX (l'annotation), une seule fois. */
function remplacerKatex(fragment: string): string {
  const marque = '<span class="katex"';
  let sortie = "";
  let i = 0;
  while (i < fragment.length) {
    const debut = fragment.indexOf(marque, i);
    if (debut < 0) {
      sortie += fragment.slice(i);
      break;
    }
    sortie += fragment.slice(i, debut);
    const fin = finSpan(fragment, debut);
    const bloc = fragment.slice(debut, fin);
    const annotation = /<annotation\b[^>]*>([\s\S]*?)<\/annotation>/i.exec(bloc);
    sortie += annotation ? decoder(annotation[1] ?? "") : "";
    i = fin;
  }
  return sortie;
}

function texteTitre(fragment: string): string {
  const sansCommentaire = fragment.replace(
    /<a\b[^>]*\bancre-commentaire\b[^>]*>[\s\S]*?<\/a>/gi,
    "",
  );
  const sansFormule = remplacerKatex(sansCommentaire).replace(/<math\b[^>]*>[\s\S]*?<\/math>/gi, "");
  const texte = decoder(sansFormule.replace(/<[^>]+>/g, ""));
  return texte.replace(/\s+/g, " ").trim();
}

/** Titres navigables, dans l'ordre du HTML rendu. */
export function extraireSommaire(html: string): EntreeSommaire[] {
  const entrees: EntreeSommaire[] = [];
  for (const m of html.matchAll(ENTETE)) {
    const niveau = Number(m[1]?.slice(1)) as 2 | 3 | 4;
    const id = attribut(m[2] ?? "", "id");
    if (!id || (niveau !== 2 && niveau !== 3 && niveau !== 4)) continue;
    const titre = texteTitre(m[3] ?? "") || "Sans titre";
    entrees.push({ id, niveau, titre });
  }
  return entrees;
}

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
