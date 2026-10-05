import type { Element, ElementContent, Root } from "hast";
import type { Parent } from "unist";
import { SKIP, visit } from "unist-util-visit";

/**
 * Blocs d'une copie commentée (issue #84).
 *
 * Une ligne du Markdown d'origine (vue Source, 1-based) = un élément
 * `[data-bloc]`. Une formule display, un alignement ou un bloc de code
 * qui ne se rend qu'ensemble reste **un** bloc : `data-ligne` …
 * `data-ligne-fin`. Les lignes vides ne sont pas des blocs.
 *
 * Le HTML ne dépend pas du viewport. L'`id` d'un titre (PR #137) reste
 * sur le `h2` / `h3` / `h4` ; `data-ancre` reprend cet id.
 *
 * Issue #85 : la sélection vit dans `selectionBlocs.ts`.
 * Lire `article.dataset.blocsSelectionnes` ou l'événement
 * `bellecopie:selection-blocs` (`detail.ids`).
 * - `data-bloc` — `l12` ou `l13-17`, unique dans la copie
 * - `data-ligne` — première ligne d'origine
 * - `data-ligne-fin` — dernière, seulement si la plage dépasse une ligne
 * - `data-ancre` — id du titre, quand le bloc est un titre
 */

type Position = {
  start: { line: number; column: number; offset?: number };
  end: { line: number; column: number; offset?: number };
};

type Noeud = Parent & {
  type: string;
  value?: string;
  children: Noeud[];
  data?: { hName?: string; hProperties?: Record<string, unknown> };
  url?: string;
  title?: string | null;
};

const DOLLAR_SEUL = /^\s*\$\$\s*$/;

/**
 * Ligne d'origine (1-based) de chaque ligne du Markdown normalisé
 * (délimiteurs de formules, calculs longs). Les lignes inchangées
 * gardent leur numéro : `data-ligne` vise la vue Source.
 */
export function carteLignes(origine: string, normalise: string): number[] {
  const a = origine.split("\n");
  const b = normalise.split("\n");
  if (a.length === b.length && a.every((ligne, i) => ligne === b[i])) {
    return a.map((_, i) => i + 1);
  }
  const ops = diffLignes(a, b);
  const carte = new Array<number>(b.length).fill(0);
  let p = 0;
  while (p < ops.length) {
    const op = ops[p]!;
    if (op.t === "eq") {
      carte[op.j] = op.i + 1;
      p += 1;
      continue;
    }
    const dels: number[] = [];
    const inss: number[] = [];
    while (p < ops.length && ops[p]!.t !== "eq") {
      const cur = ops[p]!;
      if (cur.t === "del") dels.push(cur.i);
      else inss.push(cur.j);
      p += 1;
    }
    if (inss.length === 0) continue;
    if (dels.length === inss.length) {
      inss.forEach((j, k) => {
        carte[j] = dels[k]! + 1;
      });
    } else if (dels.length === 1) {
      for (const j of inss) carte[j] = dels[0]! + 1;
    } else if (
      dels.length > 0 &&
      inss.length === dels.length + 2 &&
      DOLLAR_SEUL.test(b[inss[0]!] ?? "") &&
      DOLLAR_SEUL.test(b[inss[inss.length - 1]!] ?? "")
    ) {
      carte[inss[0]!] = dels[0]! + 1;
      for (let k = 0; k < dels.length; k++) carte[inss[k + 1]!] = dels[k]! + 1;
      carte[inss[inss.length - 1]!] = dels[dels.length - 1]! + 1;
    } else if (dels.length === 0) {
      let prec = 1;
      for (let q = p - inss.length - 1; q >= 0; q--) {
        const avant = ops[q]!;
        if (avant.t === "eq") {
          prec = avant.i + 1;
          break;
        }
      }
      const apres = p < ops.length ? ops[p]! : undefined;
      const suivant = apres?.t === "eq" ? apres.i + 1 : a.length;
      const versLeSuivant = apres?.t === "eq" && /^\\begin\{/.test(a[apres.i] ?? "");
      for (const j of inss) carte[j] = versLeSuivant ? suivant : prec;
    } else {
      inss.forEach((j, k) => {
        const di = Math.min(dels.length - 1, Math.floor((k * dels.length) / inss.length));
        carte[j] = dels[di]! + 1;
      });
    }
  }
  for (let j = 0; j < carte.length; j++) {
    if (!carte[j]) carte[j] = j > 0 ? carte[j - 1]! : 1;
  }
  return carte;
}

type DiffOp = { t: "eq"; i: number; j: number } | { t: "del"; i: number } | { t: "ins"; j: number };

/** Myers, O(ND). La normalisation ne touche que les formules : D reste petit. */
function diffLignes(a: string[], b: string[]): DiffOp[] {
  const n = a.length;
  const m = b.length;
  const max = n + m;
  let v = new Map<number, number>([[1, 0]]);
  const trace: Map<number, number>[] = [];
  let done = false;
  for (let d = 0; d <= max && !done; d++) {
    trace.push(new Map(v));
    const next = new Map<number, number>();
    for (let k = -d; k <= d; k += 2) {
      let x: number;
      if (k === -d || (k !== d && (v.get(k - 1) ?? -1) < (v.get(k + 1) ?? -1))) x = v.get(k + 1) ?? 0;
      else x = (v.get(k - 1) ?? 0) + 1;
      let y = x - k;
      while (x < n && y < m && a[x] === b[y]) {
        x += 1;
        y += 1;
      }
      next.set(k, x);
      if (x >= n && y >= m) {
        done = true;
        break;
      }
    }
    v = next;
  }
  const ops: DiffOp[] = [];
  let x = n;
  let y = m;
  for (let d = trace.length - 1; d >= 0; d--) {
    const vv = trace[d]!;
    const k = x - y;
    const prevK =
      k === -d || (k !== d && (vv.get(k - 1) ?? -1) < (vv.get(k + 1) ?? -1)) ? k + 1 : k - 1;
    const prevX = d === 0 ? 0 : (vv.get(prevK) ?? 0);
    const prevY = prevX - prevK;
    while (x > prevX && y > prevY) {
      ops.push({ t: "eq", i: x - 1, j: y - 1 });
      x -= 1;
      y -= 1;
    }
    if (d === 0) break;
    if (x === prevX) {
      ops.push({ t: "ins", j: y - 1 });
      y -= 1;
    } else {
      ops.push({ t: "del", i: x - 1 });
      x -= 1;
    }
  }
  ops.reverse();
  return ops;
}

function positionLigne(ligne: number): Position {
  return { start: { line: ligne, column: 1 }, end: { line: ligne, column: 1 } };
}

function cloner(n: Noeud, children: Noeud[]): Noeud {
  const copie: Noeud = { type: n.type, children };
  if (n.url !== undefined) copie.url = n.url;
  if (n.title !== undefined) copie.title = n.title;
  if (n.data) copie.data = n.data;
  return copie;
}

const ATOME = new Set(["inlineMath", "inlineCode", "image", "html", "break", "math"]);

function mathMultiligne(n: Noeud): boolean {
  if (ATOME.has(n.type) && n.position && n.position.start.line !== n.position.end.line) return true;
  return (n.children ?? []).some(mathMultiligne);
}

/** Découpe le phrasé d'un paragraphe : une entrée par ligne source (normalisée). */
function groupesParLigne(enfants: Noeud[], ligneDefaut: number): Map<number, Noeud[]> {
  const lignes = new Map<number, Noeud[]>();
  const ajouter = (ligne: number, n: Noeud) => {
    const liste = lignes.get(ligne);
    if (liste) liste.push(n);
    else lignes.set(ligne, [n]);
  };
  const visiter = (n: Noeud) => {
    if (n.type === "text") {
      const debut = n.position?.start.line ?? ligneDefaut;
      (n.value ?? "").split("\n").forEach((value, i) => {
        if (value.trim()) ajouter(debut + i, { type: "text", value, children: [] });
      });
      return;
    }
    if (ATOME.has(n.type) || !n.children) {
      ajouter(n.position?.start.line ?? ligneDefaut, n);
      return;
    }
    for (const [ligne, sous] of groupesParLigne(n.children, n.position?.start.line ?? ligneDefaut)) {
      ajouter(ligne, cloner(n, sous));
    }
  };
  for (const enfant of enfants) visiter(enfant);
  return lignes;
}

function blocListe(enfants: Noeud[], ligne: number, suite: boolean): Noeud {
  return {
    type: "ligne",
    children: enfants,
    position: positionLigne(ligne),
    data: {
      hName: "div",
      hProperties: suite ? { className: ["bloc-suite"] } : {},
    },
  };
}

/**
 * Une ligne de paragraphe = un paragraphe. Dans une puce, un `div`
 * (un `<p>` y serait déballé, et le `data-bloc` disparaîtrait).
 * Formule display (`math`) : enveloppée, KaTeX remplace le `<pre>`
 * mais le `div` garde la position.
 */
export function decouperEnLignes(option?: { actif?: boolean }) {
  return (arbre: Noeud) => {
    if (!option?.actif) return;
    visit(arbre, (noeud, index, parent) => {
      if (!parent || typeof index !== "number") return;
      // Formule display ou HTML de bloc : un seul bloc. Le HTML brut
      // reste du texte (préparerCopie), mais la ligne est sélectionnable.
      const conteneur = parent.type === "root" || parent.type === "blockquote" || parent.type === "listItem";
      if ((noeud.type === "math" || noeud.type === "html") && conteneur) {
        const enveloppe: Noeud = {
          type: "enveloppe",
          position: noeud.position,
          children: [noeud],
        };
        parent.children![index] = enveloppe;
        return [SKIP, index + 1];
      }
      if (noeud.type !== "paragraph" || !noeud.position) return;
      if (mathMultiligne(noeud)) return;
      const groupes = groupesParLigne(noeud.children ?? [], noeud.position.start.line);
      const numeros = [...groupes.keys()].sort((a, b) => a - b);
      const plusieurs = numeros.length > 1;
      const dansListe = parent.type === "listItem";
      if (!plusieurs && !dansListe) return;
      if (numeros.length === 0) return;
      const blocs = numeros.map((ligne, i) => {
        const enfants = groupes.get(ligne) ?? [];
        if (dansListe) return blocListe(enfants, ligne, i > 0);
        const paragraphe: Noeud = {
          type: "paragraph",
          children: enfants,
          position: positionLigne(ligne),
        };
        if (i > 0) paragraphe.data = { hProperties: { className: ["bloc-suite"] } };
        return paragraphe;
      });
      parent.children!.splice(index, 1, ...blocs);
      return [SKIP, index + blocs.length];
    });
  };
}

const BALISES = new Set(["p", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "li", "hr", "table", "tr", "div", "blockquote"]);

function classesDe(noeud: Element): string[] {
  const brut = noeud.properties.className;
  if (Array.isArray(brut)) return brut.map(String);
  if (typeof brut === "string" && brut) return [brut];
  return [];
}

function poser(noeud: Element, cle: string, valeur: string) {
  (noeud.properties as Record<string, unknown>)[cle] = valeur;
}

function ajouterClasse(noeud: Element, nom: string) {
  const classes = classesDe(noeud);
  if (!classes.includes(nom)) classes.push(nom);
  noeud.properties.className = classes;
}

/**
 * Pose `data-bloc` sur chaque bloc feuille. Un conteneur (liste,
 * citation) dont un enfant est déjà un bloc n'est pas marqué : #85
 * ne sélectionne que `[data-bloc]`, sans doublon.
 */
export function marquerBlocs(arbre: Root, origine: readonly number[]) {
  const marquer = (noeud: Element): boolean => {
    let enfant = false;
    for (const fils of noeud.children) {
      if (fils.type === "element" && marquer(fils)) enfant = true;
    }
    if (enfant) return false;
    if (!BALISES.has(noeud.tagName)) return false;
    if (classesDe(noeud).some((c) => c === "katex" || c.startsWith("katex-"))) return false;
    const pos = noeud.position;
    if (!pos) return false;
    const debut = origine[pos.start.line - 1] ?? pos.start.line;
    const fin = origine[pos.end.line - 1] ?? pos.end.line;
    poser(noeud, "dataLigne", String(debut));
    if (fin !== debut) poser(noeud, "dataLigneFin", String(fin));
    poser(noeud, "dataBloc", fin !== debut ? `l${debut}-${fin}` : `l${debut}`);
    const id = noeud.properties.id;
    if ((noeud.tagName === "h2" || noeud.tagName === "h3" || noeud.tagName === "h4") && id) {
      poser(noeud, "dataAncre", String(id));
    }
    ajouterClasse(noeud, "bloc");
    return true;
  };
  for (const fils of arbre.children as ElementContent[]) {
    if (fils.type === "element") marquer(fils);
  }
}
