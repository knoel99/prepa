/**
 * Parseur Markdown → HTML léger côté serveur (TS pur, sans `unified` ni `katex`).
 *
 * Produit le même HTML sémantique que `rendreTexte` (`htmlCopie.ts`) pour les fiches :
 * - titres (`h1` → `.document__titre`, `h2`/`h3`/`h4` ancrés et cliquables) ;
 * - formules normalisées laissées dans `<code class="language-math …">` (rendues par KaTeX côté client) ;
 * - tableaux GFM, listes imbriquées, blocs de code, citations, `<hr>` ;
 * - alertes `[!INDICATION|METHODE|PIEGE|JURY]` et replis `<details>` du mode guidé ;
 * - figures `<figure class="figure-corrige">` pour les images seules dans un paragraphe ;
 * - `dir="auto"` sur les blocs de texte, HTML brut neutralisé, URL filtrées par `urlSure`.
 */
import { ancre, normaliserMaths, reparerConversion, SEUIL_CALCUL_LONG, urlSure } from "../lib/mathsPur.ts";
import { CLASSE_REPLIABLE } from "../lib/replis.ts";

export type TypeAlerte = "indication" | "methode" | "piege" | "jury";

const TITRES_ALERTE: Record<TypeAlerte, string> = {
  indication: "Indication",
  methode: "Méthode",
  piege: "Piège",
  jury: "Attentes du jury",
};

const CLASSES: Record<string, string> = {
  h2: "scroll-mt-24 mt-12 border-t border-filet pt-8 font-display text-xl font-semibold text-encre",
  h3: "scroll-mt-24 mt-7 font-display text-lg font-medium text-encre",
  h4: "scroll-mt-24 mt-5 font-display font-semibold text-encre",
  p: "my-5 leading-[1.9]",
  ul: "my-5 list-disc pl-6",
  ol: "my-5 list-decimal pl-6",
  blockquote: "my-6 border-l-2 border-sanguine pl-4 italic text-encre-douce",
  hr: "my-10 border-filet",
};

const RE_HTML_SPECIAL = /[&<>"]/;
const RE_AUTOLIEN = /<((?:https?:\/\/|mailto:)[^>\s]+)>/y;
const RE_URL_NUE = /https?:\/\/[^\s<>"'`]+/y;

export function echHtml(s: string): string {
  if (!RE_HTML_SPECIAL.test(s)) return s;
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function idDisponible(base: string, pris: Set<string>): string {
  if (!pris.has(base)) return base;
  let n = 2;
  while (pris.has(`${base}-${n}`)) n += 1;
  return `${base}-${n}`;
}

type Bloc =
  | { sorte: "titre"; niveau: 1 | 2 | 3 | 4 | 5 | 6; brut: string; html: string; id?: string; texteBrut: string }
  | { sorte: "alerte"; type: TypeAlerte; corpsHtml: string }
  | { sorte: "html"; html: string; estTitre?: boolean };

const MARQUEUR_ALERTE = /^\s*\[!(INDICATION|METHODE|PIEGE|JURY)\][ \t]*(?:\r?\n)?/i;

/** Extrait le texte brut visible d'un segment Markdown inline (pour les ancres `id` des titres). */
function texteInlineBrut(src: string): string {
  const morceaux: string[] = [];
  let debut = 0;
  let i = 0;
  const vider = (fin: number) => {
    if (fin > debut) morceaux.push(src.slice(debut, fin));
  };
  while (i < src.length) {
    const c = src[i]!;
    if (c === "\\" && i + 1 < src.length && /[\\`*_{}[\]()#+\-.!~|$<>]/.test(src[i + 1]!)) {
      vider(i);
      morceaux.push(src[i + 1]!);
      i += 2;
      debut = i;
      continue;
    }
    if (c === "`") {
      let n = 1;
      while (src[i + n] === "`") n += 1;
      const fin = src.indexOf("`".repeat(n), i + n);
      if (fin !== -1) {
        vider(i);
        morceaux.push(src.slice(i + n, fin).trim());
        i = fin + n;
        debut = i;
        continue;
      }
    }
    if (c === "$") {
      const dbl = src[i + 1] === "$";
      const delim = dbl ? "$$" : "$";
      const fin = trouverFinMath(src, i + delim.length, dbl);
      if (fin !== -1) {
        vider(i);
        morceaux.push(reparerConversion(src.slice(i + delim.length, fin)));
        i = fin + delim.length;
        debut = i;
        continue;
      }
    }
    if (c === "[" || (c === "!" && src[i + 1] === "[")) {
      const img = c === "!";
      const parsed = lireLienOuImage(src, i);
      if (parsed) {
        vider(i);
        morceaux.push(img ? parsed.texte : texteInlineBrut(parsed.texte));
        i = parsed.fin;
        debut = i;
        continue;
      }
    }
    if (c === "*" || c === "_" || c === "~") {
      if (src.startsWith("**", i) || src.startsWith("__", i) || src.startsWith("~~", i)) {
        const delim = src.slice(i, i + 2);
        const fin = src.indexOf(delim, i + 2);
        if (fin !== -1 && fin > i + 2) {
          vider(i);
          morceaux.push(texteInlineBrut(src.slice(i + 2, fin)));
          i = fin + 2;
          debut = i;
          continue;
        }
      }
      if (c !== "~") {
        const fin = src.indexOf(c, i + 1);
        if (fin !== -1 && fin > i + 1 && (c !== "_" || !estInterieurMot(src, i, fin))) {
          vider(i);
          morceaux.push(texteInlineBrut(src.slice(i + 1, fin)));
          i = fin + 1;
          debut = i;
          continue;
        }
      }
    }
    i += 1;
  }
  if (debut === 0) return src;
  vider(src.length);
  return morceaux.join("");
}

function estInterieurMot(s: string, debut: number, fin: number): boolean {
  const avant = debut > 0 ? s[debut - 1]! : "";
  const apres = fin + 1 < s.length ? s[fin + 1]! : "";
  return /[A-Za-z0-9À-ɏ]/.test(avant) && /[A-Za-z0-9À-ɏ]/.test(apres);
}

function trouverFinMath(src: string, depart: number, dbl: boolean): number {
  if (!dbl) {
    // Une formule inline `$...$` ne commence pas par un espace si un seul caractère, ou évite `$ 5`.
    if (depart >= src.length) return -1;
  }
  for (let i = depart; i < src.length; i += 1) {
    const c = src[i]!;
    if (c === "\\") {
      i += 1;
      continue;
    }
    if (dbl) {
      if (c === "$" && src[i + 1] === "$") return i;
    } else if (c === "$") {
      if (i === depart) return -1;
      if (src[i + 1] === "$") continue;
      return i;
    }
  }
  return -1;
}

function lireLienOuImage(src: string, debut: number): { texte: string; url: string; fin: number; img: boolean } | null {
  const img = src[debut] === "!";
  const crochet = img ? debut + 1 : debut;
  if (src[crochet] !== "[") return null;
  let prof = 1;
  let i = crochet + 1;
  while (i < src.length && prof > 0) {
    const c = src[i]!;
    if (c === "\\") {
      i += 2;
      continue;
    }
    if (c === "[") prof += 1;
    else if (c === "]") prof -= 1;
    i += 1;
  }
  if (prof !== 0 || src[i] !== "(") return null;
  const texte = src.slice(crochet + 1, i - 1);
  let p = 1;
  let j = i + 1;
  while (j < src.length && p > 0) {
    const c = src[j]!;
    if (c === "\\") {
      j += 2;
      continue;
    }
    if (c === "(") p += 1;
    else if (c === ")") p -= 1;
    j += 1;
  }
  if (p !== 0) return null;
  let brutUrl = src.slice(i + 1, j - 1).trim();
  // Retire un éventuel titre `url "titre"`
  const mTitre = /^(\S+)\s+["'(][\s\S]*["')]$/.exec(brutUrl);
  if (mTitre) brutUrl = mTitre[1]!;
  if (brutUrl.startsWith("<") && brutUrl.endsWith(">")) brutUrl = brutUrl.slice(1, -1);
  return { texte, url: brutUrl, fin: j, img };
}

/** Rend les éléments inline Markdown en HTML sûr, par tranches pour limiter les allocations V8. */
function rendreInline(src: string): string {
  const morceaux: string[] = [];
  let debut = 0;
  let i = 0;
  const vider = (fin: number) => {
    if (fin > debut) morceaux.push(echHtml(src.slice(debut, fin)));
  };

  while (i < src.length) {
    const c = src[i]!;

    // Échappement backslash
    if (c === "\\" && i + 1 < src.length) {
      const suiv = src[i + 1]!;
      if (/[\\`*_{}[\]()#+\-.!~|$<>]/.test(suiv)) {
        vider(i);
        morceaux.push(echHtml(suiv));
        i += 2;
        debut = i;
        continue;
      }
      if (suiv === "\n") {
        vider(i);
        morceaux.push("<br>");
        i += 2;
        debut = i;
        continue;
      }
    }

    // Fin de ligne avec 2+ espaces -> <br>
    if (c === " " && src[i + 1] === " ") {
      let j = i + 2;
      while (src[j] === " ") j += 1;
      if (src[j] === "\n") {
        vider(i);
        morceaux.push("<br>");
        i = j + 1;
        debut = i;
        continue;
      }
      i = j;
      continue;
    }

    // Code inline
    if (c === "`") {
      let n = 1;
      while (src[i + n] === "`") n += 1;
      const fin = src.indexOf("`".repeat(n), i + n);
      if (fin !== -1) {
        let code = src.slice(i + n, fin).replace(/\r?\n/g, " ");
        if (code.length >= 2 && code.startsWith(" ") && code.endsWith(" ") && code.trim().length > 0) {
          code = code.slice(1, -1);
        }
        vider(i);
        morceaux.push(`<code>${echHtml(code)}</code>`);
        i = fin + n;
        debut = i;
        continue;
      }
    }

    // Formules maths inline / display
    if (c === "$") {
      const dbl = src[i + 1] === "$";
      const delim = dbl ? "$$" : "$";
      const fin = trouverFinMath(src, i + delim.length, dbl);
      if (fin !== -1) {
        const brut = src.slice(i + delim.length, fin);
        const tex = reparerConversion(brut);
        const cls = dbl ? "language-math math-display" : "language-math math-inline";
        vider(i);
        morceaux.push(`<code class="${cls}">${echHtml(tex)}</code>`);
        i = fin + delim.length;
        debut = i;
        continue;
      }
    }

    // Image ou lien Markdown
    if (c === "[" || (c === "!" && src[i + 1] === "[")) {
      const parsed = lireLienOuImage(src, i);
      if (parsed) {
        const sure = urlSure(parsed.url);
        vider(i);
        if (parsed.img) {
          morceaux.push(`<img src="${echHtml(sure)}" alt="${echHtml(parsed.texte)}">`);
        } else {
          morceaux.push(`<a href="${echHtml(sure)}">${rendreInline(parsed.texte)}</a>`);
        }
        i = parsed.fin;
        debut = i;
        continue;
      }
    }

    // Autolien `<https://...>` ou `<mailto:...>`
    if (c === "<") {
      RE_AUTOLIEN.lastIndex = i;
      const mAuto = RE_AUTOLIEN.exec(src);
      if (mAuto) {
        const url = mAuto[1]!;
        const sure = urlSure(url);
        const etiquette = url.startsWith("mailto:") ? url.slice(7) : url;
        vider(i);
        morceaux.push(`<a href="${echHtml(sure)}">${echHtml(etiquette)}</a>`);
        i += mAuto[0].length;
        debut = i;
        continue;
      }
    }

    // Lien GFM nu `https://...`
    if (c === "h" && (src.startsWith("https://", i) || src.startsWith("http://", i))) {
      const prev = i > 0 ? src[i - 1]! : " ";
      if (!/[A-Za-z0-9]/.test(prev)) {
        RE_URL_NUE.lastIndex = i;
        const mUrl = RE_URL_NUE.exec(src);
        if (mUrl) {
          let url = mUrl[0]!;
          while (/[.,;:!?)]$/.test(url)) {
            if (url.endsWith(")") && (url.match(/\(/g)?.length ?? 0) >= (url.match(/\)/g)?.length ?? 0)) break;
            url = url.slice(0, -1);
          }
          const sure = urlSure(url);
          vider(i);
          morceaux.push(`<a href="${echHtml(sure)}">${echHtml(url)}</a>`);
          i += url.length;
          debut = i;
          continue;
        }
      }
    }

    // Gras `**` ou `__`
    if ((c === "*" && src[i + 1] === "*") || (c === "_" && src[i + 1] === "_")) {
      const delim = src.slice(i, i + 2);
      const fin = trouverFermetureEmphase(src, i + 2, delim);
      if (fin !== -1 && (c !== "_" || !estInterieurMot(src, i, fin + 1))) {
        vider(i);
        morceaux.push(`<strong class="font-semibold">${rendreInline(src.slice(i + 2, fin))}</strong>`);
        i = fin + 2;
        debut = i;
        continue;
      }
    }

    // Barré GFM `~~` (singleTilde: false)
    if (c === "~" && src[i + 1] === "~") {
      const fin = src.indexOf("~~", i + 2);
      if (fin !== -1 && fin > i + 2) {
        vider(i);
        morceaux.push(`<del>${rendreInline(src.slice(i + 2, fin))}</del>`);
        i = fin + 2;
        debut = i;
        continue;
      }
    }

    // Italique `*` ou `_`
    if (c === "*" || c === "_") {
      const fin = trouverFermetureEmphase(src, i + 1, c);
      if (fin !== -1 && (c !== "_" || !estInterieurMot(src, i, fin))) {
        vider(i);
        morceaux.push(`<em>${rendreInline(src.slice(i + 1, fin))}</em>`);
        i = fin + 1;
        debut = i;
        continue;
      }
    }

    i += 1;
  }

  if (debut === 0) return echHtml(src);
  vider(src.length);
  return morceaux.join("");
}

function trouverFermetureEmphase(src: string, depart: number, delim: string): number {
  if (depart >= src.length || /\s/.test(src[depart]!)) return -1;
  for (let i = depart; i < src.length; i += 1) {
    const c = src[i]!;
    if (c === "\\") {
      i += 1;
      continue;
    }
    if (c === "`") {
      let n = 1;
      while (src[i + n] === "`") n += 1;
      const f = src.indexOf("`".repeat(n), i + n);
      if (f !== -1) {
        i = f + n - 1;
        continue;
      }
    }
    if (c === "$") {
      const dbl = src[i + 1] === "$";
      const d = dbl ? "$$" : "$";
      const f = trouverFinMath(src, i + d.length, dbl);
      if (f !== -1) {
        i = f + d.length - 1;
        continue;
      }
    }
    if (src.startsWith(delim, i) && i > depart && !/\s/.test(src[i - 1]!)) {
      if (delim.length === 1 && src[i + 1] === delim) {
        i += 1;
        continue;
      }
      return i;
    }
  }
  return -1;
}

function decouperCellulesTableau(ligne: string): string[] {
  let s = ligne.trim();
  if (s.startsWith("|")) s = s.slice(1);
  if (s.endsWith("|") && !s.endsWith("\\|")) s = s.slice(0, -1);
  const cellules: string[] = [];
  const morceaux: string[] = [];
  let debut = 0;
  let dansCode = false;
  let dansMath = false;
  for (let i = 0; i < s.length; i += 1) {
    const c = s[i]!;
    if (c === "\\" && s[i + 1] === "|") {
      if (i > debut) morceaux.push(s.slice(debut, i));
      morceaux.push("|");
      i += 1;
      debut = i + 1;
      continue;
    }
    if (c === "`") dansCode = !dansCode;
    else if (c === "$" && !dansCode) dansMath = !dansMath;
    if (c === "|" && !dansCode && !dansMath) {
      if (i > debut) morceaux.push(s.slice(debut, i));
      cellules.push(morceaux.join("").trim());
      morceaux.length = 0;
      debut = i + 1;
    }
  }
  if (s.length > debut) morceaux.push(s.slice(debut));
  cellules.push(morceaux.join("").trim());
  return cellules;
}

function lireAlignementsTableau(ligne: string): ("" | "left" | "center" | "right")[] | null {
  const s = ligne.trim();
  if (!s.includes("-") || !/^\|?[\s:|-]+\|?$/.test(s)) return null;
  const cols = decouperCellulesTableau(s);
  if (cols.length === 0) return null;
  const alignements: ("" | "left" | "center" | "right")[] = [];
  for (const col of cols) {
    if (!/^:?-{1,}:?$/.test(col)) return null;
    if (col.startsWith(":") && col.endsWith(":")) alignements.push("center");
    else if (col.endsWith(":")) alignements.push("right");
    else if (col.startsWith(":")) alignements.push("left");
    else alignements.push("");
  }
  return alignements;
}

function estLigneVide(l: string): boolean {
  return l.trim().length === 0;
}

function estSeparateurHr(l: string): boolean {
  return /^[ ]{0,3}(?:([-*_])[ \t]*){3,}$/.test(l) && /^([ ]{0,3})([-*_])(?:\s*\2){2,}\s*$/.test(l);
}

function estDebutBlocSpecial(lignes: string[], idx: number): boolean {
  const l = lignes[idx]!;
  if (estLigneVide(l)) return true;
  if (/^[ ]{0,3}(?:`{3,}|~{3,})/.test(l)) return true;
  if (/^[ ]{0,3}\$\$[ \t]*$/.test(l)) return true;
  if (/^[ ]{0,3}#{1,6}(?:[ \t]+|$)/.test(l)) return true;
  if (estSeparateurHr(l)) return true;
  if (/^[ ]{0,3}>/.test(l)) return true;
  if (/^[ ]{0,3}(?:[-*+]|\d+[.)])[ \t]+/.test(l)) return true;
  if (idx + 1 < lignes.length && l.includes("|") && lireAlignementsTableau(lignes[idx + 1]!) !== null) return true;
  return false;
}

function construireFigure(alt: string, src: string): string | null {
  const sure = urlSure(src).trim();
  if (!sure) return null;
  const altPropre = alt.trim();
  const aria = altPropre ? `Ouvrir en grand : ${altPropre}` : "Ouvrir la figure en grand";
  const lien = `<a href="${echHtml(sure)}" target="_blank" rel="noopener" class="figure-corrige__agrandir" aria-label="${echHtml(aria)}">Ouvrir en grand</a>`;
  const legende = altPropre ? `${echHtml(altPropre)} ${lien}` : lien;
  return `<figure class="figure-corrige"><div class="figure-corrige__carte"><img src="${echHtml(sure)}" alt="${echHtml(altPropre)}" loading="lazy" decoding="async" class="figure-corrige__image"></div><figcaption class="figure-corrige__legende" dir="auto">${legende}</figcaption></figure>`;
}

type EtatAncres = { pris: Set<string>; idH2: string; idH3: string };

function parserBlocs(lignes: string[], etat: EtatAncres): Bloc[] {
  const blocs: Bloc[] = [];
  let i = 0;

  while (i < lignes.length) {
    const ligne = lignes[i]!;
    if (estLigneVide(ligne)) {
      i += 1;
      continue;
    }

    // 1. Bloc de code clôturé ``` ou ~~~
    const mCode = /^[ ]{0,3}(`{3,}|~{3,})([^\n]*)$/.exec(ligne);
    if (mCode) {
      const cloture = mCode[1]!;
      const car = cloture[0]!;
      const lang = mCode[2]!.trim().split(/\s+/)[0] ?? "";
      const corps: string[] = [];
      i += 1;
      while (i < lignes.length) {
        if (new RegExp(`^[ ]{0,3}${car}{${cloture.length},}[ \\t]*$`).test(lignes[i]!)) {
          i += 1;
          break;
        }
        corps.push(lignes[i]!);
        i += 1;
      }
      const cls = lang ? ` class="language-${echHtml(lang)}"` : "";
      blocs.push({ sorte: "html", html: `<pre><code${cls}>${echHtml(corps.join("\n"))}\n</code></pre>` });
      continue;
    }

    // 2. Bloc math $$ seul sur sa ligne
    if (/^[ ]{0,3}\$\$[ \t]*$/.test(ligne)) {
      const corps: string[] = [];
      i += 1;
      while (i < lignes.length && !/^[ ]{0,3}\$\$[ \t]*$/.test(lignes[i]!)) {
        corps.push(lignes[i]!);
        i += 1;
      }
      if (i < lignes.length) i += 1;
      const tex = reparerConversion(corps.join("\n").trim());
      blocs.push({ sorte: "html", html: `<pre><code class="language-math math-display">${echHtml(tex)}</code></pre>` });
      continue;
    }

    // 3. Titres ATX
    const mTitre = /^[ ]{0,3}(#{1,6})(?:[ \t]+(.*?))?[ \t]*#*$/.exec(ligne);
    if (mTitre) {
      const niveau = mTitre[1]!.length as 1 | 2 | 3 | 4 | 5 | 6;
      const brut = (mTitre[2] ?? "").trim();
      const texteBrut = texteInlineBrut(brut);
      const inlineHtml = rendreInline(brut);
      if (niveau === 1) {
        etat.idH2 = "";
        etat.idH3 = "";
        blocs.push({
          sorte: "titre",
          niveau: 1,
          brut,
          texteBrut,
          html: `<p class="document__titre" dir="auto">${inlineHtml}</p>`,
        });
      } else if (niveau === 2) {
        const id = ancre(texteBrut);
        etat.pris.add(id);
        etat.idH2 = id;
        etat.idH3 = "";
        const attrId = id ? ` id="${echHtml(id)}"` : "";
        blocs.push({
          sorte: "titre",
          niveau: 2,
          brut,
          texteBrut,
          id,
          html: `<h2 class="${CLASSES.h2}"${attrId} dir="auto">${inlineHtml}</h2>`,
        });
      } else if (niveau === 3 || niveau === 4) {
        const libelle = ancre(texteBrut) || "sans-titre";
        const parentId = niveau === 3 ? etat.idH2 : etat.idH3 || etat.idH2;
        const base = parentId ? `${parentId}-${libelle}` : libelle;
        const id = idDisponible(base, etat.pris);
        etat.pris.add(id);
        if (niveau === 3) etat.idH3 = id;
        const tag = niveau === 3 ? "h3" : "h4";
        const lien = `<a href="#${encodeURIComponent(id)}" class="ancre-titre">${inlineHtml}</a>`;
        blocs.push({
          sorte: "titre",
          niveau,
          brut,
          texteBrut,
          id,
          html: `<${tag} class="${CLASSES[tag]}" id="${echHtml(id)}" dir="auto">${lien}</${tag}>`,
        });
      } else {
        const tag = `h${niveau}`;
        blocs.push({
          sorte: "titre",
          niveau,
          brut,
          texteBrut,
          html: `<${tag} dir="auto">${inlineHtml}</${tag}>`,
        });
      }
      i += 1;
      continue;
    }

    // 4. Ligne horizontale <hr>
    if (estSeparateurHr(ligne)) {
      blocs.push({ sorte: "html", html: `<hr class="${CLASSES.hr}">` });
      i += 1;
      continue;
    }

    // 5. Citation `>` et alertes `[!INDICATION|METHODE|PIEGE|JURY]`
    if (/^[ ]{0,3}>/.test(ligne)) {
      const citees: string[] = [];
      while (i < lignes.length && /^[ ]{0,3}>/.test(lignes[i]!)) {
        citees.push(lignes[i]!.replace(/^[ ]{0,3}>[ ]?/, ""));
        i += 1;
      }
      const premiereNonVide = citees.findIndex((l) => !estLigneVide(l));
      const mAlerte = premiereNonVide >= 0 ? MARQUEUR_ALERTE.exec(citees[premiereNonVide]!) : null;
      if (mAlerte) {
        const type = mAlerte[1]!.toLowerCase() as TypeAlerte;
        citees[premiereNonVide] = citees[premiereNonVide]!.slice(mAlerte[0].length);
        const sousBlocs = parserBlocs(citees, etat);
        const corpsHtml = sousBlocs.map((b) => rendreBlocSimple(b)).join("\n");
        blocs.push({ sorte: "alerte", type, corpsHtml });
      } else {
        const sousBlocs = parserBlocs(citees, etat);
        const corpsHtml = sousBlocs.map((b) => rendreBlocSimple(b)).join("\n");
        blocs.push({ sorte: "html", html: `<blockquote class="${CLASSES.blockquote}">${corpsHtml}</blockquote>` });
      }
      continue;
    }

    // 6. Tableau GFM
    if (i + 1 < lignes.length && ligne.includes("|")) {
      const alignements = lireAlignementsTableau(lignes[i + 1]!);
      if (alignements) {
        const entetes = decouperCellulesTableau(ligne);
        i += 2;
        const rangees: string[][] = [];
        while (i < lignes.length && !estLigneVide(lignes[i]!) && lignes[i]!.includes("|")) {
          rangees.push(decouperCellulesTableau(lignes[i]!));
          i += 1;
        }
        const ths = entetes
          .map((c, idx) => {
            const al = alignements[idx] ? ` align="${alignements[idx]}"` : "";
            return `<th${al}>${rendreInline(c)}</th>`;
          })
          .join("");
        const trs = rangees
          .map((r) => {
            const tds = alignements
              .map((al, idx) => {
                const attr = al ? ` align="${al}"` : "";
                return `<td${attr}>${rendreInline(r[idx] ?? "")}</td>`;
              })
              .join("");
            return `<tr>${tds}</tr>`;
          })
          .join("");
        blocs.push({
          sorte: "html",
          html: `<table><thead><tr>${ths}</tr></thead><tbody>${trs}</tbody></table>`,
        });
        continue;
      }
    }

    // 7. Listes ul / ol
    const mListe = /^([ ]{0,3})(?:([-*+])|(\d+)[.)])[ \t]+(.*)$/.exec(ligne);
    if (mListe) {
      const ordonnee = Boolean(mListe[3]);
      const depart = ordonnee ? Number(mListe[3]) : 1;
      const items: string[][] = [];
      const reMeme = ordonnee ? /^([ ]{0,3})(\d+)[.)][ \t]+(.*)$/ : /^([ ]{0,3})([-*+])[ \t]+(.*)$/;
      while (i < lignes.length) {
        const ml = reMeme.exec(lignes[i]!);
        if (ml) {
          const contenuItem: string[] = [ml[3]!];
          const indentCont = ml[0].length - ml[3]!.length;
          i += 1;
          while (i < lignes.length) {
            const suiv = lignes[i]!;
            if (estLigneVide(suiv)) {
              // Saut de ligne : continue l'item si la ligne d'après est indentée
              const apres = lignes[i + 1];
              if (apres !== undefined && /^[ \t]{2,}\S/.test(apres)) {
                contenuItem.push("");
                i += 1;
                continue;
              }
              break;
            }
            if (reMeme.test(suiv)) break;
            if (/^[ ]{0,3}(?:`{3,}|~{3,}|#{1,6}[ \t]|>|\$\$[ \t]*$)/.test(suiv) || estSeparateurHr(suiv)) break;
            if (ordonnee && /^[ ]{0,3}[-*+][ \t]+/.test(suiv)) break;
            if (!ordonnee && /^[ ]{0,3}\d+[.)][ \t]+/.test(suiv)) break;
            // Retrait de l'indentation de l'item
            const stripped = suiv.startsWith(" ".repeat(Math.min(indentCont, 4)))
              ? suiv.slice(Math.min(indentCont, 4))
              : suiv.replace(/^[ \t]{1,4}/, "");
            contenuItem.push(stripped);
            i += 1;
          }
          items.push(contenuItem);
          // Avance sur une éventuelle ligne vide entre deux items de la même liste
          if (i < lignes.length && estLigneVide(lignes[i]!) && i + 1 < lignes.length && reMeme.test(lignes[i + 1]!)) {
            i += 1;
          }
        } else {
          break;
        }
      }
      const liHtml = items
        .map((itemLignes) => {
          const aSousBloc = itemLignes.some(
            (l, k) =>
              k > 0 &&
              (estLigneVide(l) || /^[ ]{0,3}(?:[-*+]|\d+[.)])[ \t]+/.test(l) || /^[ ]{0,3}(?:```|~~~|\$\$|>)/.test(l)),
          );
          if (!aSousBloc) {
            return `<li dir="auto">${rendreInline(itemLignes.join("\n").trim())}</li>`;
          }
          const sous = parserBlocs(itemLignes, etat).map((b) => rendreBlocSimple(b)).join("\n");
          return `<li dir="auto">${sous}</li>`;
        })
        .join("");
      const tag = ordonnee ? "ol" : "ul";
      const startAttr = ordonnee && depart !== 1 ? ` start="${depart}"` : "";
      blocs.push({ sorte: "html", html: `<${tag} class="${CLASSES[tag]}"${startAttr}>${liHtml}</${tag}>` });
      continue;
    }

    // 8. Paragraphe
    const para: string[] = [ligne];
    i += 1;
    while (i < lignes.length && !estDebutBlocSpecial(lignes, i)) {
      para.push(lignes[i]!);
      i += 1;
    }
    const brutPara = para.join("\n").trim();

    // Cas 8a : paragraphe contenant uniquement une image -> <figure class="figure-corrige">
    if (brutPara.startsWith("![")) {
      const parsed = lireLienOuImage(brutPara, 0);
      if (parsed && parsed.img && parsed.fin === brutPara.length) {
        const fig = construireFigure(parsed.texte, parsed.url);
        if (fig) {
          blocs.push({ sorte: "html", html: fig });
          continue;
        }
      }
    }

    // Cas 8b : paragraphe contenant uniquement `$$...$$` sur une ligne -> <div><code class="language-math math-display">
    if (brutPara.startsWith("$$") && brutPara.endsWith("$$") && brutPara.length > 4) {
      const fin = trouverFinMath(brutPara, 2, true);
      if (fin === brutPara.length - 2) {
        const tex = reparerConversion(brutPara.slice(2, fin).trim());
        blocs.push({
          sorte: "html",
          html: `<div><code class="language-math math-display">${echHtml(tex)}</code></div>`,
        });
        continue;
      }
    }

    // Cas 8c : formule inline `$...$` seule sur sa ligne et longue (>= 45 chars) -> marquée `data-seule="1"` pour KaTeX client
    if (para.length === 1 && brutPara.startsWith("$") && !brutPara.startsWith("$$") && brutPara.endsWith("$")) {
      const fin = trouverFinMath(brutPara, 1, false);
      if (fin === brutPara.length - 1) {
        const tex = reparerConversion(brutPara.slice(1, fin));
        if (tex.length >= SEUIL_CALCUL_LONG) {
          blocs.push({
            sorte: "html",
            html: `<p class="${CLASSES.p}" dir="auto"><code class="language-math math-inline" data-seule="1">${echHtml(tex)}</code></p>`,
          });
          continue;
        }
      }
    }

    blocs.push({ sorte: "html", html: `<p class="${CLASSES.p}" dir="auto">${rendreInline(brutPara)}</p>` });
  }

  return blocs;
}

function rendreBlocSimple(bloc: Bloc): string {
  if (bloc.sorte === "alerte") {
    const titre = TITRES_ALERTE[bloc.type];
    return `<aside class="alerte alerte--${bloc.type}" role="note" aria-label="${echHtml(titre)}" data-alerte="${bloc.type}"><p class="alerte__titre" aria-hidden="true">${echHtml(titre)}</p>${bloc.corpsHtml}</aside>`;
  }
  return bloc.html;
}

function estSolution(b: Bloc): boolean {
  return b.sorte === "titre" && (b.niveau === 4 || b.niveau === 5) && /^solution\b/i.test(b.texteBrut.trim());
}

function estEncadreVisible(b: Bloc): boolean {
  return b.sorte === "alerte" && (b.type === "methode" || b.type === "piege" || b.type === "jury");
}

/**
 * Rend un texte Markdown côté serveur en HTML sûr, formules laissées en LaTeX
 * (`<code class="language-math …">`), alertes et replis du mode guidé compris.
 */
export function rendreTexteServeur(contenu: string, options?: { guide?: boolean }): string {
  const source = normaliserMaths(contenu).replace(/\r\n/g, "\n");
  const etat: EtatAncres = { pris: new Set(), idH2: "", idH3: "" };
  const blocs = parserBlocs(source.split("\n"), etat);

  if (!options?.guide) {
    return blocs.map(rendreBlocSimple).join("\n");
  }

  const sortie: string[] = [];
  let numero = 0;
  const solutionsDecalees = blocs.some((b) => estSolution(b) && b.sorte === "titre" && b.niveau === 5);

  for (let i = 0; i < blocs.length; i += 1) {
    const b = blocs[i]!;
    if (
      b.sorte === "titre" &&
      (b.niveau === 2 || b.niveau === 3 || (solutionsDecalees && b.niveau === 4 && !estSolution(b)))
    ) {
      numero = 0;
    }

    if (b.sorte === "alerte" && b.type === "indication") {
      numero += 1;
      sortie.push(
        `<details class="alerte alerte--indication ${CLASSE_REPLIABLE}" data-alerte="indication"><summary class="alerte__titre">${TITRES_ALERTE.indication} ${numero}</summary><div class="alerte__corps">${b.corpsHtml}</div></details>`,
      );
      continue;
    }

    if (estSolution(b)) {
      const contenuSol: string[] = [rendreBlocSimple(b)];
      let j = i + 1;
      while (j < blocs.length && blocs[j]!.sorte !== "titre" && !estEncadreVisible(blocs[j]!)) {
        contenuSol.push(rendreBlocSimple(blocs[j]!));
        j += 1;
      }
      sortie.push(
        `<details class="solution ${CLASSE_REPLIABLE}"><summary class="solution__resume">Voir la solution</summary>${contenuSol.join("\n")}</details>`,
      );
      i = j - 1;
      continue;
    }

    sortie.push(rendreBlocSimple(b));
  }

  return sortie.join("\n");
}
