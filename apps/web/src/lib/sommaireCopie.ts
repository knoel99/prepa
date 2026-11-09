/**
 * Sommaire d'une copie commentée (issue #157).
 *
 * Les entrées sont les titres déjà rendus (`h2`, `h3`, `h4`) : le `id`
 * est celui posé par `htmlCopie` (le même que `data-ancre` sur le bloc).
 * Aucun slug n'est recalculé. Le volet ne fait que pointer vers ces ancres.
 * Le libellé ignore le lien « Commenter » et le MathML de KaTeX.
 *
 * Deux libellés par entrée :
 * - `titre`, texte brut lisible (`O_n(ℝ)`, jamais `\mathrm{O}_n(\mathbb{R})`),
 *   pour `title`, `aria-label` et tout usage textuel ;
 * - `titreHtml`, présent seulement si le titre contient une formule et qu'un
 *   moteur de rendu est fourni : le texte échappé, et chaque formule rendue
 *   par KaTeX (mêmes options et macros que la copie, cf. `formuleEnLigne`
 *   dans `htmlCopie.ts`). Une formule refusée retombe sur son texte brut.
 */

export type EntreeSommaire = {
  /** `id` du titre, cible de l'ancre. */
  id: string;
  /** 2 partie, 3 question, 4 sous-question — le niveau rendu, pas un autre découpage. */
  niveau: 2 | 3 | 4;
  titre: string;
  /** HTML du libellé, formules KaTeX comprises (absent sans formule). */
  titreHtml?: string;
};

/** Rend une formule TeX en ligne ; `null` si elle ne passe pas. */
export type RenduFormule = (tex: string) => string | null;

type Morceau = { tex: false; valeur: string } | { tex: true; valeur: string };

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

/** Découpe un titre en texte et formules KaTeX (source TeX lue dans l'annotation). */
function morceaux(fragment: string): Morceau[] {
  const marque = '<span class="katex"';
  const sortie: Morceau[] = [];
  const texte = (html: string) => {
    const brut = decoder(html.replace(/<math\b[^>]*>[\s\S]*?<\/math>/gi, "").replace(/<[^>]+>/g, ""));
    if (brut) sortie.push({ tex: false, valeur: brut });
  };
  let i = 0;
  while (i < fragment.length) {
    const debut = fragment.indexOf(marque, i);
    if (debut < 0) {
      texte(fragment.slice(i));
      break;
    }
    texte(fragment.slice(i, debut));
    const fin = finSpan(fragment, debut);
    const bloc = fragment.slice(debut, fin);
    const annotation = /<annotation\b[^>]*>([\s\S]*?)<\/annotation>/i.exec(bloc);
    const tex = annotation ? decoder(annotation[1] ?? "").trim() : "";
    if (tex) sortie.push({ tex: true, valeur: tex });
    i = fin;
  }
  return sortie;
}

const DOUBLE: Record<string, string> = {
  R: "ℝ", C: "ℂ", N: "ℕ", Z: "ℤ", Q: "ℚ", K: "𝕂", P: "ℙ", E: "𝔼", H: "ℍ",
};

const SYMBOLES: Record<string, string> = {
  to: "→", rightarrow: "→", mapsto: "↦", longrightarrow: "⟶", Rightarrow: "⇒", Leftrightarrow: "⇔",
  iff: "⟺", implies: "⟹", in: "∈", notin: "∉", subset: "⊂", subseteq: "⊆", cup: "∪", cap: "∩",
  leq: "≤", le: "≤", geq: "≥", ge: "≥", neq: "≠", ne: "≠", approx: "≈", sim: "∼", equiv: "≡",
  times: "×", cdot: "·", circ: "∘", otimes: "⊗", oplus: "⊕", pm: "±", infty: "∞", partial: "∂",
  nabla: "∇", forall: "∀", exists: "∃", emptyset: "∅", varnothing: "∅", sum: "∑", prod: "∏",
  int: "∫", sqrt: "√", top: "⊤", ldots: "…", dots: "…", cdots: "⋯", perp: "⊥", langle: "⟨", rangle: "⟩",
  lvert: "|", rvert: "|", vert: "|", lVert: "‖", rVert: "‖", Vert: "‖", mid: "|",
  alpha: "α", beta: "β", gamma: "γ", delta: "δ", epsilon: "ε", varepsilon: "ε", zeta: "ζ",
  eta: "η", theta: "θ", vartheta: "ϑ", iota: "ι", kappa: "κ", lambda: "λ", mu: "μ", nu: "ν",
  xi: "ξ", pi: "π", rho: "ρ", sigma: "σ", tau: "τ", phi: "φ", varphi: "φ", chi: "χ", psi: "ψ",
  omega: "ω", Gamma: "Γ", Delta: "Δ", Theta: "Θ", Lambda: "Λ", Xi: "Ξ", Pi: "Π", Sigma: "Σ",
  Phi: "Φ", Psi: "Ψ", Omega: "Ω", C: "ℂ", Q: "ℚ", R: "ℝ", N: "ℕ", Z: "ℤ",
  quad: " ", qquad: " ", ",": " ", ";": " ", ":": " ", "!": "", " ": " ",
  "{": "{", "}": "}", "%": "%", "&": "&", "#": "#", "_": "_", "$": "$",
};

/**
 * Texte brut lisible d'une formule : `\mathrm{O}_n(\mathbb{R})` → `O_n(ℝ)`.
 * Approximation pour `title` et lecteurs d'écran, pas un rendu.
 */
export function texteDeTex(tex: string): string {
  let r = tex
    .replace(/\\mathbb\s*\{\s*([A-Za-z])\s*\}/g, (_, l: string) => DOUBLE[l] ?? l)
    .replace(/\\mathbb\s*([A-Za-z])/g, (_, l: string) => DOUBLE[l] ?? l)
    .replace(/\\(?:left|right|big|Big|bigg|Bigg)[lr]?(?![A-Za-z])/g, "")
    .replace(/\\abs\s*\{([^{}]*)\}/g, "|$1|")
    .replace(/\\norm\s*\{([^{}]*)\}/g, "‖$1‖")
    .replace(/\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}/g, "($1)/($2)");
  // Commandes de style ou d'habillage : on garde l'argument.
  r = r.replace(
    /\\(?:mathrm|mathbf|mathit|mathsf|mathtt|mathcal|mathscr|mathfrak|boldsymbol|bm|text|textrm|textbf|textit|operatorname|mbox|hat|widehat|tilde|widetilde|bar|overline|underline|vec|overrightarrow|dot|ddot)\*?(?![A-Za-z])/g,
    "",
  );
  r = r.replace(/\\([A-Za-z]+|.)(?=([A-Za-z{]?))/g, (_, nom: string, suite: string) => {
    const connu = SYMBOLES[nom];
    if (connu !== undefined) return connu;
    // Commande inconnue (`\sin`, `\ker`) : son nom, séparé d'un argument collé.
    return /^[A-Za-z]+$/.test(nom) ? (suite ? `${nom} ` : nom) : "";
  });
  // Indice ou exposant groupé : `_{n∈ℕ}` → `_(n∈ℕ)`, `^{2}` → `^2`.
  for (let avant = ""; avant !== r; ) {
    avant = r;
    r = r.replace(/([_^])\s*\{([^{}]*)\}/g, (_, signe: string, x: string) =>
      x.trim().length > 1 ? `${signe}(${x.trim()})` : `${signe}${x.trim()}`,
    );
  }
  return r
    .replace(/[{}]/g, "")
    .replace(/~/g, " ")
    .replace(/\s+/g, " ")
    .replace(/\s*([_^])\s*/g, "$1")
    .trim();
}

function echapper(texte: string): string {
  return texte.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

function propre(texte: string): string {
  return texte.replace(/\s+/g, " ").trim();
}

function libelles(fragment: string, rendre?: RenduFormule): { titre: string; titreHtml?: string } {
  const sansCommentaire = fragment.replace(
    /<a\b[^>]*\bancre-commentaire\b[^>]*>[\s\S]*?<\/a>/gi,
    "",
  );
  const liste = morceaux(sansCommentaire);
  const titre = propre(liste.map((m) => (m.tex ? texteDeTex(m.valeur) : m.valeur)).join(""));
  if (!rendre || !liste.some((m) => m.tex) || !titre) return { titre };
  // Espaces de bord retirés comme pour `titre`, sans toucher l'intérieur des formules.
  const html = liste
    .map((m, index) => {
      if (!m.tex) {
        let v = m.valeur.replace(/\s+/g, " ");
        if (index === 0) v = v.trimStart();
        if (index === liste.length - 1) v = v.trimEnd();
        return echapper(v);
      }
      let rendu: string | null = null;
      try {
        rendu = rendre(m.valeur);
      } catch {
        rendu = null;
      }
      return rendu ?? echapper(texteDeTex(m.valeur));
    })
    .join("");
  return { titre, titreHtml: html };
}

/** Titres navigables, dans l'ordre du HTML rendu. */
export function extraireSommaire(html: string, rendre?: RenduFormule): EntreeSommaire[] {
  const entrees: EntreeSommaire[] = [];
  for (const m of html.matchAll(ENTETE)) {
    const niveau = Number(m[1]?.slice(1)) as 2 | 3 | 4;
    const id = attribut(m[2] ?? "", "id");
    if (!id || (niveau !== 2 && niveau !== 3 && niveau !== 4)) continue;
    const { titre, titreHtml } = libelles(m[3] ?? "", rendre);
    entrees.push(titre ? (titreHtml ? { id, niveau, titre, titreHtml } : { id, niveau, titre }) : { id, niveau, titre: "Sans titre" });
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
