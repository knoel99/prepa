/**
 * Utilitaires purs (sans dépendance) pour l'ancrage, les URL sûres et la préparation
 * des formules mathématiques. Partagés entre le rendu serveur léger (`markdownServeur.ts`),
 * le rendu client KaTeX (`katex-client.ts`) et la suite de tests (`htmlCopie.ts`).
 */

/** Slug d'ancre d'un titre, repris tel quel par le sommaire. */
export function ancre(texte: string): string {
  return texte
    .toLowerCase()
    .replace(/[^\wÀ-ɏ]+/g, "-")
    .replace(/^-|-$/g, "");
}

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

/**
 * Formules KaTeX : couleur d'erreur sobre et macros courantes absentes de KaTeX.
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

/** Bloc de code clôturé (``` ou ~~~), capturé avec sa clôture. */
const BLOC_CODE = /(^[ \t]*(`{3,}|~{3,})[^\n]*\n[\s\S]*?^[ \t]*\2[ \t]*$)/m;

/**
 * Applique `transformer` au texte hors des blocs de code clôturés ; le code en
 * ligne est mis de côté pendant la transformation, puis remis tel quel.
 */
export function horsCode(contenu: string, transformer: (texte: string) => string): string {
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

/**
 * Délimiteurs que les parseurs Markdown/$ ne lisent pas, ramenés à `$` / `$$`.
 */
export function normaliserMaths(contenu: string): string {
  if (!/\\[([]|\\begin\{|^[ \t]*\$\$/m.test(contenu)) return contenu;
  return horsCode(contenu, normaliserTexte);
}

const ACCENTS = "vec|hat|widehat|bar|overline|tilde|widetilde|dot|ddot|check|acute|grave|breve|mathring|overrightarrow";
const SYMBOLES =
  "alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|iota|kappa|lambda|mu|nu|xi|pi|varpi|rho|varrho|sigma|varsigma|tau|upsilon|phi|varphi|chi|psi|omega|Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|ell|imath|jmath|nabla|partial|hbar|hslash";
const SANS_ARGUMENT = String.raw`(?=\s*(?:$|[_^}\])=,.;:+\-*/<>|&!']|\\(?:[,;:! ]|right|left|[Bb]igg?[lr]?|wedge|vee|cdot|times|[lr]angle|[lr]?[vV]ert|q?quad|[lcd]?dots|to|[rR]ightarrow|[lL]eftarrow|[lg]eq?|neq?|approx|simeq|sim|equiv|propto|in|perp|parallel|pm|mp|ast|star|circ)(?![A-Za-z])))`;
const ACCENT_APRES = new RegExp(
  String.raw`(\\(?:${SYMBOLES})(?![A-Za-z])|(?<!\\[A-Za-z]*)[A-Za-z])\s*\\(${ACCENTS})(?![A-Za-z])${SANS_ARGUMENT}`,
  "g",
);
const ACCENT_SEUL = new RegExp(String.raw`\\(${ACCENTS})(?![A-Za-z])${SANS_ARGUMENT}`, "g");
const INDICE_VIDE = /([_^])(?=\s*(?:$|[}\]),=&_^]))/g;
const LEFT_RIGHT = /\\(?:left|right)(?![A-Za-z])\s*\.?/g;
const SUSPECT = new RegExp(String.raw`\\(?:${ACCENTS}|left|right)(?![A-Za-z])|[_^]\s*(?:$|[}\]),=&_^])`);

const FLECHE_LIMITE =
  /-+\s*_\{([^{}]+)\}\s*-+\s*_\{((?:\\prime\s*)*)\\rightarrow\}((?:\s*-*\s*_\{[^{}]+\})*)\s*-*\s*\\rightarrow(?![A-Za-z])((?:\s*_\{[^{}]+\})*)/g;
const MORCEAU_LIMITE = /^(?:[+-]|\d+|\\infty|[a-z]|\\[a-zA-Z]+)$/;

function flecheLimite(tout: string, variable: string, primes: string, avant: string, apres: string): string {
  const morceaux = [...`${avant}${apres}`.matchAll(/_\{([^{}]+)\}/g)].map((m) => m[1]!.trim());
  const lettres = morceaux.filter((m) => /^(?:[a-z]|\\(?!infty)[a-zA-Z]+)$/.test(m)).length;
  if (morceaux.length === 0 || lettres > 1 || !morceaux.every((m) => MORCEAU_LIMITE.test(m))) return tout;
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

/**
 * Réparations sûres d'une formule que KaTeX refuse, validées par le prédicat `valide`.
 */
export function reparerFormuleAvec(
  tex: string,
  valide: (candidat: string) => boolean,
): string | null {
  if (!SUSPECT.test(tex) || valide(tex)) return null;
  let r = tex.replace(ACCENT_APRES, "{\\$2{$1}}").replace(ACCENT_SEUL, "\\$1{}").replace(INDICE_VIDE, "$1{}");
  if (/\\(?:left|right)(?![A-Za-z])/.test(r) && !valide(r)) r = r.replace(LEFT_RIGHT, "");
  return r !== tex && valide(r) ? r : null;
}

export const SEUIL_CALCUL_LONG = 45;

const RELATIONS =
  String.raw`\\xrightarrow(?:\[[^\]]*\])?\{[^{}]*\}|\\(?:implies|Leftrightarrow|Rightarrow|Leftarrow|iff|Longrightarrow|Longleftrightarrow|leqslant|geqslant|leq|geq|neq|ne|approx|equiv|simeq|sim)(?![A-Za-z])`;
const OUVRANT = new RegExp(String.raw`^\\(?:left|[Bb]igg?l)(?![A-Za-z])`);
const FERMANT = new RegExp(String.raw`^\\(?:right|[Bb]igg?r)(?![A-Za-z])`);
const RELATION = new RegExp(`^(?:${RELATIONS})`);

type OpRel = { debut: number; fin: number; tex: string };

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

export function relationsNiveau0(tex: string): OpRel[] {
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
      const composeGauche = prev !== "" && "=<>:!~".includes(prev);
      const composeDroite = next !== "" && "=:".includes(next);
      if (!composeGauche && !composeDroite) ops.push({ debut: i, fin: i + 1, tex: "=" });
    }
    return 0;
  });
  return ops;
}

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

export function construireAligned(tex: string, valide: (candidat: string) => boolean): string | null {
  const ops = relationsNiveau0(tex);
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
  return valide(aligned) ? aligned : null;
}
