import { toText } from "hast-util-to-text";
import { urlAttributes } from "html-url-attributes";
import type { Element, ElementContent, Root, Text } from "hast";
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

import { hrefDiscussions, slugValide } from "./discussions.ts";

/** Slug d'ancre partagé avec le sommaire (CopieSelector). */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-12 border-t border-plume/10 pt-8 font-display text-xl font-semibold text-plume",
  h3: "scroll-mt-24 mt-7 font-display text-lg font-medium text-plume",
  h4: "scroll-mt-24 mt-5 font-display font-semibold text-plume",
  p: "my-5 leading-[1.9]",
  ul: "my-5 list-disc pl-6",
  ol: "my-5 list-decimal pl-6",
  strong: "font-semibold",
  blockquote: "my-6 border-l-2 border-sanguine pl-4 italic text-plume/70",
  hr: "my-10 border-plume/10",
};

/** Premier identifiant libre : le libellé nu, puis `-2`, `-3`, … */
function idDisponible(base: string, pris: Set<string>): string {
  if (!pris.has(base)) return base;
  let n = 2;
  while (pris.has(`${base}-${n}`)) n += 1;
  return `${base}-${n}`;
}

/** Le titre devient un lien vers son propre `id`. Le `id` reste sur le titre. */
function rendreCliquable(noeud: Element, id: string) {
  const lien: Element = {
    type: "element",
    tagName: "a",
    properties: {
      href: `#${encodeURIComponent(id)}`,
      className: ["ancre-titre"],
    },
    children: noeud.children,
  };
  noeud.children = [lien];
}

function ajouterCommentaire(noeud: Element, slug: string, id: string) {
  const lien: Element = {
    type: "element",
    tagName: "a",
    properties: {
      href: hrefDiscussions(slug, null, id),
      className: ["ancre-commentaire"],
    },
    children: [{ type: "text", value: "Commenter" } satisfies Text],
  };
  noeud.children.push(lien);
}

/**
 * Prépare l'arbre avant compilation.
 * `position` (ligne, colonne) ne part pas dans le HTML : c'était la prop `node`.
 * Le HTML brut du Markdown redevient du texte, comme avec react-markdown.
 *
 * Les niveaux `h2` / `h3` / `h4` et leurs `id` ne dépendent pas du viewport :
 * le même Markdown donne le même HTML à 390 px et à 1280 px.
 * `h2` : slug du libellé seul, comme avant (les fils déjà posés visent cet id).
 * `h3` et `h4` : slug du parent + libellé, puis `-2`, `-3` si le id est pris.
 */
function preparerCopie(slug?: string) {
  const slugOk = slug && slugValide(slug) ? slug : "";
  return (arbre: Root) => {
    const pris = new Set<string>();
    let idH2 = "";
    let idH3 = "";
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
      const tag = noeud.tagName;
      if (tag === "h1") {
        idH2 = "";
        idH3 = "";
      } else if (tag === "h2") {
        // Ne pas préfixer ni dédoublonner : un id déjà en base doit rester valide.
        if (noeud.properties.id == null) {
          noeud.properties.id = ancre(toText(noeud));
        }
        const id = String(noeud.properties.id ?? "");
        pris.add(id);
        idH2 = id;
        idH3 = "";
        if (slugOk && id) ajouterCommentaire(noeud, slugOk, id);
      } else if (tag === "h3" || tag === "h4") {
        if (noeud.properties.id == null) {
          const libelle = ancre(toText(noeud)) || "sans-titre";
          const parentId = tag === "h3" ? idH2 : idH3 || idH2;
          const base = parentId ? `${parentId}-${libelle}` : libelle;
          noeud.properties.id = idDisponible(base, pris);
        }
        const id = String(noeud.properties.id ?? "");
        pris.add(id);
        if (tag === "h3") idH3 = id;
        if (id) {
          rendreCliquable(noeud, id);
          if (slugOk) ajouterCommentaire(noeud, slugOk, id);
        }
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

/**
 * Symboles que la conversion PDF → Markdown a décomposés. KaTeX les accepte,
 * mais les affiche de travers ; seule la suite complète est remplacée :
 * - flèche « tend vers » dont la limite écrite dessous a été entrelacée :
 *   `-_{n}-_{\rightarrow}-_{\infty}\rightarrow` (« ──→ » et « n → ∞ »).
 *   Variantes relevées : `--_{+}-_{\infty}\rightarrow` (n → +∞),
 *   `-\rightarrow_{0}`, `-_{1}-\rightarrow_{+}` (s → 1⁺),
 *   `-_{k}-_{\prime\rightarrow}` (k′ → ∞). Devient `\xrightarrow[n\to\infty]{}`.
 *   Limite faite d'autre chose que signes, nombres, \infty et une lettre
 *   (`-_{G}-_{e}-_{n}`…) : laissée telle quelle ;
 * - barre de négation écrite après le symbole : `\in/` (∉) devient `\notin`,
 *   `/=` (≠) devient `\neq`. Seulement dans les formules : le code
 *   (`x /= 2`) n'est jamais touché ;
 * - deux termes empilés entre parenthèses (coefficient binomial, petit
 *   vecteur colonne) écrits en indice et exposant d'une base vide :
 *   `\bigl(_{m}^{2m}\bigr)` devient `\genfrac(){0pt}{}{2m}{m}`, le
 *   même dessin que le PDF, sans décider s'il s'agit d'un binomial.
 */
const FLECHE_LIMITE =
  /-+\s*_\{([^{}]+)\}\s*-+\s*_\{((?:\\prime\s*)*)\\rightarrow\}((?:\s*-*\s*_\{[^{}]+\})*)\s*-*\s*\\rightarrow(?![A-Za-z])((?:\s*_\{[^{}]+\})*)/g;
/** Morceaux admis dans la limite : signe, nombre, \infty, une lettre. */
const MORCEAU_LIMITE = /^(?:[+-]|\d+|\\infty|[a-z]|\\[a-zA-Z]+)$/;

function flecheLimite(tout: string, variable: string, primes: string, avant: string, apres: string): string {
  const morceaux = [...`${avant}${apres}`.matchAll(/_\{([^{}]+)\}/g)].map((m) => m[1]!.trim());
  const lettres = morceaux.filter((m) => /^(?:[a-z]|\\(?!infty)[a-zA-Z]+)$/.test(m)).length;
  if (morceaux.length === 0 || lettres > 1 || !morceaux.every((m) => MORCEAU_LIMITE.test(m))) return tout;
  // `1` puis `+` : limite à droite, 1⁺.
  const dernier = morceaux[morceaux.length - 1]!;
  const cible =
    morceaux.length > 1 && /^[+-]$/.test(dernier)
      ? `${morceaux.slice(0, -1).join(" ")}^{${dernier}}`
      : morceaux.join(" ");
  const prime = "'".repeat((primes.match(/\\prime/g) ?? []).length);
  return `\\xrightarrow[${variable.trim()}${prime}\\to ${cible}]{}`;
}

const NON_APPARTIENT = /\\in\s*\/(?!=)\s*/g;
const EMPILES =
  /\\([Bb]igg?)l\(\s*(?:_\{([^{}]+)\}\s*\^\{([^{}]+)\}|\^\{([^{}]+)\}\s*_\{([^{}]+)\})\s*\\\1r\)/g;
const DIFFERENT = /(?<![/<>!=:])\/=(?!=)\s*/g;

export function reparerConversion(tex: string): string {
  let r = tex;
  if (r.includes("\\rightarrow}")) r = r.replace(FLECHE_LIMITE, flecheLimite);
  if (/\\[Bb]igg?l\(\s*[_^]/.test(r)) {
    r = r.replace(EMPILES, (_, _taille, bas1?: string, haut1?: string, haut2?: string, bas2?: string) =>
      `\\genfrac(){0pt}{}{${(haut1 ?? haut2 ?? "").trim()}}{${(bas1 ?? bas2 ?? "").trim()}}`,
    );
  }
  if (r.includes("/")) {
    r = r.replace(NON_APPARTIENT, "\\notin ").replace(DIFFERENT, "\\neq ");
  }
  return r;
}
