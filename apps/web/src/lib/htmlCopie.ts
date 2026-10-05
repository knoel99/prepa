import { toText } from "hast-util-to-text";
import { urlAttributes } from "html-url-attributes";
import type { Element, ElementContent, Root } from "hast";
import katex from "katex";
import { defaultUrlTransform } from "react-markdown";
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";
import { SKIP, visit } from "unist-util-visit";
import type { VFile } from "vfile";

/** Slug d'ancre partagé avec le sommaire (CopieSelector). */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-12 border-t border-plume/10 pt-8 font-display text-xl font-semibold text-plume",
  h3: "mt-7 font-display text-lg font-medium text-plume",
  p: "my-5 leading-[1.9]",
  ul: "my-5 list-disc pl-6",
  ol: "my-5 list-decimal pl-6",
  strong: "font-semibold",
  blockquote: "my-6 border-l-2 border-sanguine pl-4 italic text-plume/70",
  hr: "my-10 border-plume/10",
};

/**
 * Prépare l'arbre avant compilation.
 * `position` (ligne, colonne) ne part pas dans le HTML : c'était la prop `node`.
 * Le HTML brut du Markdown redevient du texte, comme avec react-markdown.
 */
function preparerCopie() {
  return (arbre: Root) => {
    visit(arbre, (noeud, index, parent) => {
      delete noeud.position;

      if (noeud.type === "raw" && parent && typeof index === "number" && "value" in noeud) {
        const texte: ElementContent = { type: "text", value: String(noeud.value ?? "") };
        parent.children[index] = texte;
        return index;
      }

      if (noeud.type !== "element") return;

      const classe = CLASSES[noeud.tagName];
      if (classe && noeud.properties.className == null) {
        noeud.properties.className = classe.split(" ");
      }
      if (noeud.tagName === "h2" && noeud.properties.id == null) {
        noeud.properties.id = ancre(toText(noeud));
      }

      for (const cle of Object.keys(urlAttributes)) {
        if (!Object.hasOwn(noeud.properties, cle)) continue;
        const portee = urlAttributes[cle];
        if (portee !== null && !portee.includes(noeud.tagName)) continue;
        const valeur = noeud.properties[cle];
        noeud.properties[cle] = defaultUrlTransform(String(valeur || ""));
      }
    });
  };
}

/**
 * Formules KaTeX.
 * - Une formule qui ne passe pas reste en source, en gris lisible (pas de rouge).
 * - `strict: "ignore"` : les accents et symboles Unicode en mode math
 *   (é, °, «) sont rendus sans avertissement dans la console.
 * - Quelques macros courantes absentes de KaTeX (\R, \N et \Z existent déjà).
 */
export const GRIS_ERREUR = "#6b6b6b";

export const MACROS: Record<string, string> = {
  "\\C": "\\mathbb{C}",
  "\\Q": "\\mathbb{Q}",
  "\\abs": "\\left\\lvert #1 \\right\\rvert",
  "\\norm": "\\left\\lVert #1 \\right\\rVert",
  // Relevés dans les copies (inventaire KaTeX) :
  // `x \mapstochar-\rightarrow f(x)` (conversion PDF de ↦), `\lambdabar_C`
  // (longueur de Compton réduite), `\pi^\*` (astérisque échappé pour Markdown).
  "\\mapstochar": "\\mathrel{\\vert}",
  "\\lambdabar": "{\\bar{\\lambda}}",
  "\\*": "{*}",
};

function optionsKatex() {
  // KaTeX écrit dans `macros` (\gdef) : une copie par rendu.
  return { errorColor: GRIS_ERREUR, strict: "ignore" as const, macros: { ...MACROS } };
}

/**
 * Délimiteurs que remark-math ne lit pas, ramenés à `$` / `$$`.
 * Rien n'est réécrit sur R2 : seulement la chaîne passée au rendu.
 * - `\( … \)` (même ligne) devient `$ … $` ;
 * - `\[ … \]` devient `$$ … $$` (bloc si `\[` et `\]` sont seuls sur leur ligne) ;
 *   `\\[2pt]` (saut de ligne dans une matrice) n'est pas touché ;
 * - `\begin{align}` … `\end{align}` hors de toute formule est enveloppé dans `$$` ;
 * - `$$a = …` ouvert en début de ligne et fermé quelques lignes plus bas
 *   (`… = b$$`) : remark-math y voit une clôture `$$` dont la première ligne
 *   serait l'info, et la formule avalait la suite. On remet `$$` seul sur
 *   sa ligne, avant et après.
 * Les blocs de code et le code en ligne sont laissés tels quels.
 */
export function normaliserMaths(contenu: string): string {
  if (!/\\[([]|\\begin\{|^[ \t]*\$\$/m.test(contenu)) return contenu;
  const morceaux = contenu.split(/(^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t]*\2[ \t]*$)/m);
  let sortie = "";
  for (let i = 0; i < morceaux.length; i += 3) {
    sortie += normaliserTexte(morceaux[i]);
    if (i + 1 < morceaux.length) sortie += morceaux[i + 1];
  }
  return sortie;
}

const DISPLAY_SUR_LIGNES = /^([ \t]*)\$\$([^\n$]*\S[^\n$]*)\n((?:(?![ \t]*\n)[^\n]*\n)*?)([^\n]*?)\$\$[ \t]*$/gm;
/** `\[` seul sur sa ligne … `\]` seul sur sa ligne, sans ligne vide entre les deux. */
const CROCHETS_BLOC = /^([ \t]*)\\\[[ \t]*\n((?:(?!\n[ \t]*\n)[\s\S])*?)\n[ \t]*\\\][ \t]*$/gm;
const ENV_HORS_FORMULE = /^([ \t]*)\\begin\{(align|equation|gather|multline)(\*?)\}([\s\S]*?)\\end\{\2\3\}/gm;

function normaliserTexte(texte: string): string {
  const codes: string[] = [];
  let t = texte.replace(/(`+)[^`]*?\1/g, (code) => `\u0000${codes.push(code) - 1}\u0000`);
  t = t.replace(DISPLAY_SUR_LIGNES, (_, retrait: string, premiere: string, milieu: string, derniere: string) => {
    const corps = `${retrait}${premiere}\n${milieu}${derniere}`.replace(/\n[ \t]*$/, "");
    return `${retrait}$$\n${corps}\n${retrait}$$`;
  });
  t = t.replace(CROCHETS_BLOC, "$1$$$$\n$2\n$1$$$$");
  t = t.replace(/(?<!\\)\\\[([^\n]+?)(?<!\\)\\\]/g, (_, dedans: string) => `$$${dedans}$$`);
  t = t.replace(/(?<!\\)\\\(([^\n]+?)(?<!\\)\\\)/g, (tout, dedans: string) => (dedans.includes("$") ? tout : `$${dedans}$`));
  t = t.replace(ENV_HORS_FORMULE, (tout, retrait: string, _env, _etoile, _corps, decalage: number, chaine: string) => {
    const debut = Math.max(chaine.lastIndexOf("\n\n", decalage), 0);
    const dollars = chaine.slice(debut, decalage).match(/(?<!\\)\$/g)?.length ?? 0;
    return dollars % 2 === 0 ? `${retrait}$$\n${tout}\n${retrait}$$` : tout;
  });
  return t.replace(/\u0000(\d+)\u0000/g, (_, n: string) => codes[Number(n)]);
}

const ACCENTS = "vec|hat|widehat|bar|overline|tilde|widetilde|dot|ddot|check|acute|grave|breve|mathring|overrightarrow";
const SYMBOLES =
  "alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|iota|kappa|lambda|mu|nu|xi|pi|varpi|rho|varrho|sigma|varsigma|tau|upsilon|phi|varphi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|ell|imath|jmath|nabla|partial|hbar|hslash";
/** Ce qui suit un accent et ne peut pas être son argument. */
const SANS_ARGUMENT = String.raw`(?=\s*(?:$|[_^}\])=,.;:+\-*/<>|&!']|\\(?:[,;:! ]|right|left|[Bb]igg?[lr]?|wedge|vee|cdot|times|[lr]angle|[lr]?[vV]ert|q?quad|[lcd]?dots|to|[rR]ightarrow|[lL]eftarrow|[lg]eq?|neq?|approx|simeq|sim|equiv|propto|in|perp|parallel|pm|mp|ast|star|circ)(?![A-Za-z])))`;
/** `E\vec`, `u\hat_{r}`, `\nu\tilde` : accent écrit après sa lettre (conversion PDF). */
const ACCENT_APRES = new RegExp(
  String.raw`(\\(?:${SYMBOLES})(?![A-Za-z])|(?<!\\[A-Za-z]*)[A-Za-z])\s*\\(${ACCENTS})(?![A-Za-z])${SANS_ARGUMENT}`,
  "g",
);
const ACCENT_SEUL = new RegExp(String.raw`\\(${ACCENTS})(?![A-Za-z])${SANS_ARGUMENT}`, "g");
const INDICE_VIDE = /([_^])(?=\s*(?:$|[}\]),=&_^]))/g;
const LEFT_RIGHT = /\\(?:left|right)(?![A-Za-z])\s*\.?/g;
const SUSPECT = new RegExp(String.raw`\\(?:${ACCENTS}|left|right)(?![A-Za-z])|[_^]\s*(?:$|[}\]),=&_^])`);

function passe(tex: string, displayMode: boolean): boolean {
  try {
    katex.renderToString(tex, { ...optionsKatex(), displayMode, throwOnError: true });
    return true;
  } catch {
    return false;
  }
}

/**
 * Réparations sûres d'une formule que KaTeX refuse, essayées seulement si
 * elle échoue telle quelle et gardées seulement si le résultat passe :
 * accent placé après sa lettre (`E\vec` → `{\vec{E}}`), accent sans argument
 * (`\vec{}`), indice ou exposant vide (`_{}`), `\left` / `\right` dépareillés
 * (retirés, le délimiteur reste). Sinon `null` : la source s'affiche en gris.
 */
export function reparerFormule(tex: string, displayMode = false): string | null {
  if (!SUSPECT.test(tex) || passe(tex, displayMode)) return null;
  let r = tex.replace(ACCENT_APRES, "{\\$2{$1}}").replace(ACCENT_SEUL, "\\$1{}").replace(INDICE_VIDE, "$1{}");
  // `\left(` ici, `\right)` dans la formule suivante, ou `\right\}\left\{` à l'envers.
  if (/\\(?:left|right)(?![A-Za-z])/.test(r) && !passe(r, displayMode)) r = r.replace(LEFT_RIGHT, "");
  return r !== tex && passe(r, displayMode) ? r : null;
}

const classesDe = (noeud: Element): string[] =>
  Array.isArray(noeud.properties.className) ? noeud.properties.className.map(String) : [];

/**
 * Avant KaTeX :
 * - `$$ … $$` écrit dans un paragraphe (remark-math en fait une formule
 *   en ligne) redevient une formule centrée ; seule dans son paragraphe,
 *   elle remplace le paragraphe ;
 * - les formules refusées passent par `reparerFormule`.
 */
function preparerFormules() {
  return (arbre: Root, fichier: VFile) => {
    const source = String(fichier.value);
    visit(arbre, "element", (noeud, _index, parent) => {
      const classes = classesDe(noeud);
      if (noeud.tagName !== "code" || !classes.includes("language-math")) return;
      let display = classes.includes("math-display");
      const debut = noeud.position?.start.offset;
      if (!display && typeof debut === "number" && source.startsWith("$$", debut)) {
        display = true;
        noeud.properties.className = ["language-math", "math-display"];
        const seul =
          parent?.type === "element" &&
          parent.tagName === "p" &&
          parent.children.every((c) => c === noeud || (c.type === "text" && !c.value.trim()));
        if (seul) {
          // Plus de <p class="my-5"> autour : la marge vient de .katex-display.
          parent.tagName = "div";
          parent.children = [noeud];
        }
      }
      const tex = toText(noeud, { whitespace: "pre" });
      const repare = reparerFormule(tex, display);
      if (repare !== null) noeud.children = [{ type: "text", value: repare }];
      return SKIP;
    });
  };
}

/**
 * Dessine une copie dans le navigateur, à partir du Markdown.
 * Un seul bloc HTML, formules comprises. Ce n'est pas le HTML servi :
 * CopieViewer ne l'appelle que dans un effet, après le chargement.
 */
export function htmlCopie(contenu: string): string {
  const fichier = unified()
    .use(remarkParse)
    .use(remarkMath)
    .use(remarkRehype, { allowDangerousHtml: true })
    .use(preparerFormules)
    .use(rehypeKatex, optionsKatex())
    .use(preparerCopie)
    .use(rehypeStringify)
    .processSync(normaliserMaths(contenu));

  return String(fichier);
}
