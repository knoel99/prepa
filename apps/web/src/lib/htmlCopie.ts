import type { Element, ElementContent, Root } from "hast";
import { toHtml } from "hast-util-to-html";
import { toText } from "hast-util-to-text";
import katex from "katex";
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";
import { SKIP, visit } from "unist-util-visit";
import type { VFile } from "vfile";

import { alertesCorrige } from "./alertesCorrige.ts";
import { figuresCorrige } from "./figuresCorrige.ts";
import type { EntreeSommaire } from "./sommaireCopie.ts";

/** Slug d'ancre d'un titre, repris tel quel par le sommaire. */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-12 border-t border-filet pt-8 font-display text-xl font-semibold text-encre",
  h3: "scroll-mt-24 mt-7 font-display text-lg font-medium text-encre",
  h4: "scroll-mt-24 mt-5 font-display font-semibold text-encre",
  p: "my-5 leading-[1.9]",
  ul: "my-5 list-disc pl-6",
  ol: "my-5 list-decimal pl-6",
  strong: "font-semibold",
  blockquote: "my-6 border-l-2 border-sanguine pl-4 italic text-encre-douce",
  hr: "my-10 border-filet",
};

/** Le navigateur déduit le sens de chaque bloc à partir de sa première lettre forte. */
function orienterBlocsDeTexte() {
  const blocs = new Set(["p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "figcaption"]);
  return (arbre: Root) => {
    visit(arbre, "element", (noeud) => {
      if (blocs.has(noeud.tagName)) noeud.properties.dir = "auto";
    });
  };
}

/** Premier identifiant libre : le libellé nu, puis `-2`, `-3`, … */
function idDisponible(base: string, pris: Set<string>): string {
  if (!pris.has(base)) return base;
  let n = 2;
  while (pris.has(`${base}-${n}`)) n += 1;
  return `${base}-${n}`;
}

const classesDe = (noeud: Element): string[] =>
  Array.isArray(noeud.properties.className) ? noeud.properties.className.map(String) : [];

/** Protocoles admis dans un lien ou une image ; un lien relatif ou une ancre passe aussi. */
const PROTOCOLE_SUR = /^(?:https?|mailto)$/i;

/** L'URL telle quelle si elle est relative ou d'un protocole sûr, sinon `""` (`javascript:`…). */
export function urlSure(url: string): string {
  const deuxPoints = url.indexOf(":");
  if (deuxPoints === -1) return url;
  // Un « : » après `/`, `?` ou `#` n'introduit pas de protocole.
  const avant = url.slice(0, deuxPoints);
  if (/[/?#]/.test(avant) || PROTOCOLE_SUR.test(avant)) return url;
  return "";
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

/** Texte affiché d'un nœud, sans le MathML de KaTeX (lu par les lecteurs d'écran, pas vu). */
function texteVisible(noeud: Root | ElementContent): string {
  if (noeud.type === "text") return noeud.value;
  if (noeud.type !== "element" && noeud.type !== "root") return "";
  if (noeud.type === "element" && classesDe(noeud).includes("katex-mathml")) return "";
  return noeud.children.map((enfant) => texteVisible(enfant as ElementContent)).join("");
}

const contientFormule = (noeuds: readonly ElementContent[]): boolean =>
  noeuds.some(
    (noeud) =>
      noeud.type === "element" && (classesDe(noeud).includes("katex") || contientFormule(noeud.children)),
  );

/** Entrée du sommaire d'un titre ancré : son texte, et son HTML s'il contient une formule. */
function entreeSommaire(noeud: Element, id: string, niveau: 2 | 3 | 4): EntreeSommaire {
  const enfants = noeud.children;
  const titre = texteVisible({ type: "root", children: enfants }).replace(/\u200b/g, "").replace(/\s+/g, " ").trim();
  if (!titre) return { id, niveau, titre: "Sans titre" };
  return contientFormule(enfants) ? { id, niveau, titre, titreHtml: toHtml(enfants) } : { id, niveau, titre };
}

/**
 * Prépare l'arbre avant compilation.
 * `position` (ligne, colonne) ne part pas dans le HTML. Le HTML brut du Markdown
 * redevient du texte.
 *
 * Les niveaux `h2` / `h3` / `h4` et leurs `id` ne dépendent pas du viewport :
 * le même Markdown donne le même HTML à 390 px et à 1280 px.
 * `h2` : slug du libellé seul (les liens profonds déjà partagés visent cet id).
 * `h3` et `h4` : slug du parent + libellé, puis `-2`, `-3` si le id est pris.
 * `sommaire` reçoit les titres ancrés, dans l'ordre du document.
 */
function preparerCopie(options?: { sommaire?: EntreeSommaire[] }) {
  return (arbre: Root) => {
    const pris = new Set<string>();
    let idH2 = "";
    let idH3 = "";
    visit(arbre, (noeud, index, parent) => {
      if (noeud.type === "raw" && parent && typeof index === "number" && "value" in noeud) {
        const texte: ElementContent = { type: "text", value: String(noeud.value ?? "") };
        parent.children[index] = texte;
        return index;
      }

      if (noeud.type !== "element") return;

      const classe = CLASSES[noeud.tagName];
      const classesActuelles = classesDe(noeud);
      // Sans écraser un className déjà fourni (KaTeX).
      if (classe && noeud.properties.className == null) {
        noeud.properties.className = classe.split(" ");
      }
      const tag = noeud.tagName;
      if (tag === "h1") {
        // Le h1 de la page est le nom de l'épreuve : le `#` du document devient un titre visuel.
        noeud.tagName = "p";
        noeud.properties.className = [...classesActuelles, "document__titre"];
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
      }

      for (const cle of ["href", "src"] as const) {
        const valeur = noeud.properties[cle];
        if (valeur != null) noeud.properties[cle] = urlSure(String(valeur));
      }
    });
    // Après la passe : les titres ne contiennent plus de HTML brut, les liens sont filtrés.
    visit(arbre, "element", (noeud) => {
      const niveau = { h2: 2, h3: 3, h4: 4 }[noeud.tagName] as 2 | 3 | 4 | undefined;
      const id = noeud.properties.id;
      if (!niveau || id == null || id === "") return;
      options?.sommaire?.push(entreeSommaire(noeud, String(id), niveau));
      if (niveau > 2) rendreCliquable(noeud, String(id));
      return SKIP;
    });
    visit(arbre, (noeud) => {
      delete noeud.position;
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
  return horsCode(contenu, normaliserTexte);
}

/** Bloc de code clôturé (``` ou ~~~), capturé avec sa clôture. */
const BLOC_CODE = /(^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t]*\2[ \t]*$)/m;

/**
 * Applique `transformer` au texte hors des blocs de code clôturés ; le code en
 * ligne est mis de côté pendant la transformation, puis remis tel quel.
 */
function horsCode(contenu: string, transformer: (texte: string) => string): string {
  const morceaux = contenu.split(BLOC_CODE);
  let sortie = "";
  for (let i = 0; i < morceaux.length; i += 3) {
    const codes: string[] = [];
    const texte = (morceaux[i] ?? "").replace(/(`+)[^`]*?\1/g, (code) => `\uE000${codes.push(code) - 1}\uE000`);
    sortie += transformer(texte).replace(/\uE000(\d+)\uE000/g, (_, n: string) => codes[Number(n)]!);
    if (i + 1 < morceaux.length) sortie += morceaux[i + 1];
  }
  return sortie;
}

const DISPLAY_SUR_LIGNES = /^([ \t]*)\$\$([^\n$]*\S[^\n$]*)\n((?:(?![ \t]*\n)[^\n]*\n)*?)([^\n]*?)\$\$[ \t]*$/gm;
/** `\[` seul sur sa ligne … `\]` seul sur sa ligne, sans ligne vide entre les deux. */
const CROCHETS_BLOC = /^([ \t]*)\\\[[ \t]*\n((?:(?!\n[ \t]*\n)[\s\S])*?)\n[ \t]*\\\][ \t]*$/gm;
const ENV_HORS_FORMULE = /^([ \t]*)\\begin\{(align|equation|gather|multline)(\*?)\}([\s\S]*?)\\end\{\2\3\}/gm;

function normaliserTexte(texte: string): string {
  let t = texte.replace(DISPLAY_SUR_LIGNES, (_, retrait: string, premiere: string, milieu: string, derniere: string) => {
    const corps = `${retrait}${premiere}\n${milieu}${derniere}`.replace(/\n[ \t]*$/, "");
    return `${retrait}$$\n${corps}\n${retrait}$$`;
  });
  t = t.replace(CROCHETS_BLOC, "$1$$$$\n$2\n$1$$$$");
  t = t.replace(/(?<!\\)\\\[([^\n]+?)(?<!\\)\\\]/g, (_, dedans: string) => `$$${dedans}$$`);
  t = t.replace(/(?<!\\)\\\(([^\n]+?)(?<!\\)\\\)/g, (tout, dedans: string) => (dedans.includes("$") ? tout : `$${dedans}$`));
  return t.replace(ENV_HORS_FORMULE, (tout, retrait: string, _env, _etoile, _corps, decalage: number, chaine: string) => {
    const debut = Math.max(chaine.lastIndexOf("\n\n", decalage), 0);
    const dollars = chaine.slice(debut, decalage).match(/(?<!\\)\$/g)?.length ?? 0;
    return dollars % 2 === 0 ? `${retrait}$$\n${tout}\n${retrait}$$` : tout;
  });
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

/** Longueur TeX au-delà de laquelle une formule en ligne seule sur sa ligne
 *  est passée en bloc (et découpée si c'est une chaîne d'égalités / relations
 *  propre). 45 : au-dessous, les chaînes réelles tiennent encore en une ligne
 *  sur ~358 px ; au-dessus, les glyphes larges (`\circ`, `\bigl`) s'enroulent
 *  encore. */
export const SEUIL_CALCUL_LONG = 45;

/** Flèches et inégalités TeX (noms longs avant les courts pour le match).
 *  `\xrightarrow[…]{…}` est pris avec ses arguments. */
const RELATIONS =
  String.raw`\\xrightarrow(?:\[[^\]]*\])?\{[^{}]*\}|\\(?:implies|Leftrightarrow|Rightarrow|Leftarrow|iff|Longrightarrow|Longleftrightarrow|leqslant|geqslant|leq|geq|neq|ne|approx|equiv|simeq|sim)(?![A-Za-z])`;
const OUVRANT = new RegExp(String.raw`^\\(?:left|[Bb]igg?l)(?![A-Za-z])`);
const FERMANT = new RegExp(String.raw`^\\(?:right|[Bb]igg?r)(?![A-Za-z])`);
const RELATION = new RegExp(`^(?:${RELATIONS})`);

type OpRel = { debut: number; fin: number; tex: string };

/**
 * Parcourt `tex` de `debut` à `fin` et appelle `visiter(i)` à chaque position de
 * niveau 0 : hors `{}`, `()`, `[]`, et hors `\left…\right` / `\bigl…\bigr`.
 * `visiter` renvoie le nombre de caractères qu'il consomme (0 : le parcours suit).
 */
function parcourirNiveau0(tex: string, debut: number, fin: number, visiter: (i: number) => number): void {
  let b = 0;
  let p = 0;
  let k = 0;
  let i = debut;
  while (i < fin) {
    if (b === 0 && p === 0 && k === 0) {
      const saut = visiter(i);
      if (saut > 0) {
        i += saut;
        continue;
      }
    }
    const c = tex[i]!;
    if (c === "\\") {
      const reste = tex.slice(i);
      const ouv = OUVRANT.exec(reste);
      const fer = ouv ? null : FERMANT.exec(reste);
      if (ouv || fer) {
        p = ouv ? p + 1 : Math.max(0, p - 1);
        i += (ouv ?? fer)![0].length;
        continue;
      }
      // Commande : son nom entier, ou le caractère échappé.
      i += 1;
      if (i < tex.length && /[A-Za-z]/.test(tex[i]!)) {
        while (i < tex.length && /[A-Za-z]/.test(tex[i]!)) i += 1;
      } else if (i < tex.length) {
        i += 1;
      }
      continue;
    }
    if (c === "{") b += 1;
    else if (c === "}") b = Math.max(0, b - 1);
    else if (c === "(") p += 1;
    else if (c === ")") p = Math.max(0, p - 1);
    else if (c === "[") k += 1;
    else if (c === "]") k = Math.max(0, k - 1);
    i += 1;
  }
}

/** Relations `=` / flèches / inégalités au niveau 0. Ne coupe pas `P(X = x_i)` ni `a_{i=1}`. */
function relationsNiveau0(tex: string): OpRel[] {
  const ops: OpRel[] = [];
  parcourirNiveau0(tex, 0, tex.length, (i) => {
    if (tex[i] === "\\") {
      const rel = RELATION.exec(tex.slice(i));
      if (!rel) return 0;
      ops.push({ debut: i, fin: i + rel[0].length, tex: rel[0] });
      return rel[0].length;
    }
    if (tex[i] === "=") {
      const prev = i > 0 ? tex[i - 1]! : "";
      const next = i + 1 < tex.length ? tex[i + 1]! : "";
      // Attention : `"…".includes("")` est vrai en JS — ne pas exclure un `=` en tête.
      const composeGauche = prev !== "" && "=<>:!~".includes(prev);
      const composeDroite = next !== "" && "=:".includes(next);
      if (!composeGauche && !composeDroite) ops.push({ debut: i, fin: i + 1, tex: "=" });
    }
    return 0;
  });
  return ops;
}

/** Virgule de niveau 0 qui n'est pas une décimale française (`1,5`). */
function virguleAmbigueEntre(tex: string, debut: number, fin: number): boolean {
  let ambigue = false;
  parcourirNiveau0(tex, debut, fin, (i) => {
    if (tex[i] !== ",") return 0;
    if (/\d/.test(i > 0 ? tex[i - 1]! : "") && /\d/.test(tex[i + 1] ?? "")) return 0;
    ambigue = true;
    return fin - i;
  });
  return ambigue;
}

function enAligned(tex: string, ops: OpRel[]): string | null {
  if (ops.length < 2) return null;
  if (/\\begin\{/.test(tex) || /(?<!\\)&/.test(tex)) return null;
  if (virguleAmbigueEntre(tex, ops[0]!.debut, ops[ops.length - 1]!.debut)) return null;
  const membres: string[] = [];
  let curseur = 0;
  for (const op of ops) {
    membres.push(tex.slice(curseur, op.debut).trim());
    curseur = op.fin;
  }
  membres.push(tex.slice(curseur).trim());
  // membres[0] peut être vide : chaîne qui commence par une relation (`= … = …`).
  if (membres.slice(1).some((m) => !m)) return null;
  if (!membres[0] && tex.slice(0, ops[0]!.debut).trim() !== "") return null;
  const relAt = (i: number) => (ops[i]!.tex === "=" ? "&=" : `&${ops[i]!.tex}`);
  const lignes: string[] = [];
  if (membres[0]) {
    lignes.push(`${membres[0]} ${relAt(0)} ${membres[1]}`);
    for (let i = 1; i < ops.length; i++) {
      lignes.push(`${relAt(i)} ${membres[i + 1]}`);
    }
  } else {
    for (let i = 0; i < ops.length; i++) {
      lignes.push(`${relAt(i)} ${membres[i + 1]}`);
    }
  }
  const aligned = `\\begin{aligned}\n${lignes.join(" \\\\\n")}\n\\end{aligned}`;
  return passe(aligned, true) ? aligned : null;
}

/**
 * Formules en ligne trop longues, seules sur leur ligne :
 * - chaîne d'égalités / flèches / inégalités propre (≥ 2 relations, sans
 *   virgule ambiguë de niveau 0) → `$$` + `aligned` (chaque étape à la ligne) ;
 * - sinon → `$$…$$` centré, sans inventer de coupures.
 * Jamais au milieu d'une phrase, ni dans un bloc / code en ligne.
 * Les `==` hors maths, les égalités narratives, et les définitions
 * juxtaposées (`A = …, B = …`) ne sont pas découpées.
 */
export function decouperCalculsLongs(contenu: string): string {
  if (!contenu.includes("$") || contenu.length < SEUIL_CALCUL_LONG + 2) return contenu;
  return horsCode(contenu, (texte) =>
    texte.replace(LIGNE_FORMULE, (tout, retrait: string, brut: string) => {
      const tex = reparerConversion(brut);
      if (tex.length < SEUIL_CALCUL_LONG) return tout;
      const aligned = enAligned(tex, relationsNiveau0(tex));
      if (aligned) return `${retrait}$$\n${aligned}\n${retrait}$$`;
      return `${retrait}$$\n${retrait}${tex}\n${retrait}$$`;
    }),
  );
}

const LIGNE_FORMULE = /^([ \t]*)\$([^$\n]+)\$$/gm;

/**
 * Avant KaTeX :
 * - `$$ … $$` écrit dans un paragraphe (remark-math en fait une formule
 *   en ligne) redevient une formule centrée ; seule dans son paragraphe,
 *   elle remplace le paragraphe ;
 * - les symboles décomposés par la conversion passent par `reparerConversion` ;
 * - les formules refusées passent par `reparerFormule`.
 */
function preparerFormules(options?: { katex?: boolean }) {
  const verifierKatex = options?.katex ?? true;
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
      const brut = toText(noeud, { whitespace: "pre" });
      const tex = reparerConversion(brut);
      const repare = (verifierKatex ? reparerFormule(tex, display) : null) ?? (tex !== brut ? tex : null);
      if (repare !== null) noeud.children = [{ type: "text", value: repare }];
      return SKIP;
    });
  };
}

/** Ouvrante en fin de texte, juste avant une formule : `(`, `[`, `«`, plus une espace éventuelle. */
const OUVRANTE_AVANT = /[([«][ \u00a0]?$/;
/** Fermantes et ponctuation en tête de texte, juste après une formule : `)`, `.`, ` ;`, ` »`… */
const FERMANTE_APRES = /^(?:[\s\u00a0]*[)\].,;:!?»])+/;

const estFormuleEnLigne = (noeud: ElementContent): noeud is Element =>
  noeud.type === "element" && noeud.tagName === "span" && classesDe(noeud).includes("katex");

/**
 * Après KaTeX : une formule en ligne est un inline-block, et le navigateur
 * peut couper la ligne juste avant ou juste après elle. La parenthèse
 * ouvrante restait seule en fin de ligne, le point ou le « ; » partait
 * seul au début de la suivante.
 * La ponctuation collée à la formule passe avec elle dans un
 * `<span class="math-colle">` (`white-space: nowrap` en CSS). Les blancs
 * de part et d'autre deviennent insécables (typographie française :
 * `$Gx=0$ ; si`, `« $z$ »`). Les formules centrées ne sont pas touchées.
 */
function collerPonctuationMaths() {
  return (arbre: Root) => {
    visit(arbre, "element", (noeud) => {
      const classes = classesDe(noeud);
      if (classes.includes("katex") || classes.includes("katex-display") || classes.includes("math-colle")) {
        return SKIP;
      }
      if (!noeud.children.some(estFormuleEnLigne)) return;
      const enfants: ElementContent[] = [];
      for (let i = 0; i < noeud.children.length; i++) {
        const enfant = noeud.children[i]!;
        if (!estFormuleEnLigne(enfant)) {
          if (enfant.type !== "text" || enfant.value) enfants.push(enfant);
          continue;
        }
        const colle: ElementContent[] = [];
        const avant = enfants[enfants.length - 1];
        const ouvrante = avant?.type === "text" ? OUVRANTE_AVANT.exec(avant.value) : null;
        if (avant?.type === "text" && ouvrante) {
          avant.value = avant.value.slice(0, -ouvrante[0].length);
          if (!avant.value) enfants.pop();
          colle.push({ type: "text", value: ouvrante[0].replace(" ", "\u00a0") });
        }
        colle.push(enfant);
        const apres = noeud.children[i + 1];
        const fermante = apres?.type === "text" ? FERMANTE_APRES.exec(apres.value) : null;
        if (apres?.type === "text" && fermante) {
          apres.value = apres.value.slice(fermante[0].length);
          colle.push({ type: "text", value: fermante[0].replace(/[\s\u00a0]+/g, "\u00a0") });
        }
        enfants.push(
          colle.length > 1
            ? { type: "element", tagName: "span", properties: { className: ["math-colle"] }, children: colle }
            : enfant,
        );
      }
      noeud.children = enfants;
    });
  };
}

/**
 * Dessine une copie à partir du Markdown, formules comprises, et relève ses
 * titres ancrés pour le sommaire. Lourd (KaTeX) : appelé dans le navigateur
 * seulement, par l'import différé de `CopieViewer`.
 *
 * `guide` : corrigé guidé, indications et solutions repliées (`alertesCorrige`).
 * Sans lui, les alertes `> [!…]` restent des encadrés visibles.
 */
export function rendreCopie(
  contenu: string,
  options?: { guide?: boolean },
): { html: string; sommaire: EntreeSommaire[] } {
  return rendre(contenu, { guide: options?.guide, katex: true });
}

/**
 * Même copie, formules laissées en LaTeX (`<code class="language-math">`) :
 * c'est le HTML servi par le serveur. Texte, titres, encadrés et replis y sont,
 * lisibles sans JavaScript par les robots et les agents IA, pour un coût de
 * l'ordre de la dizaine de millisecondes. KaTeX (plus de 150 ms par corrigé,
 * HTML dix fois plus lourd) reste dans le navigateur : rendu sur le serveur,
 * il saturait la petite instance Render sous l'afflux des robots.
 */
export function rendreTexte(
  contenu: string,
  options?: { guide?: boolean },
): { html: string; sommaire: EntreeSommaire[] } {
  return rendre(contenu, { guide: options?.guide, katex: false });
}

function rendre(
  contenu: string,
  options: { guide?: boolean; katex: boolean },
): { html: string; sommaire: EntreeSommaire[] } {
  const sommaire: EntreeSommaire[] = [];
  const base = unified()
    .use(remarkParse)
    // Tableaux (en-tête des modèles, revues) ; un « ~ » isolé n'est pas du texte barré.
    .use(remarkGfm, { singleTilde: false })
    .use(remarkMath)
    .use(remarkRehype, { allowDangerousHtml: true })
    .use(preparerFormules, { katex: options.katex });
  const formules = options.katex ? base.use(rehypeKatex, optionsKatex()).use(collerPonctuationMaths) : base;
  const source = options.katex ? decouperCalculsLongs(normaliserMaths(contenu)) : normaliserMaths(contenu);
  const fichier = formules
    .use(preparerCopie, { sommaire })
    .use(figuresCorrige)
    .use(alertesCorrige, { guide: options.guide })
    .use(orienterBlocsDeTexte)
    .use(rehypeStringify)
    .processSync(source);
  return { html: String(fichier), sommaire };
}

export function htmlCopie(contenu: string, options?: { guide?: boolean }): string {
  return rendreCopie(contenu, options).html;
}
