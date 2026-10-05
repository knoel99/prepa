/**
 * Question étudiante sur une sélection de blocs (issue #88).
 *
 * Les ids sont ceux de #85 : `l12` ou `l13-17`, ordre du document,
 * même chaîne que `article.dataset.blocsSelectionnes`.
 *
 * Note pour #87
 * ------------
 * La barre `QuestionBlocs` est le point d'accroche. Elle lit
 * `bellecopie:selection-blocs` (`detail.ids`). #86 pose « Modifier »
 * à côté de « Poser une question », avec ces mêmes ids, hors URL.
 * #87 s'ajoute encore à côté, troisième action, mêmes ids.
 * Le fil de question porte `blocs` et `ancre_question` : une rédaction
 * IA ne les réécrit pas, et ne réécrit pas non plus le Markdown source.
 */

export const BLOCS_MAX_NOMBRE = 400;
export const BLOCS_MAX = 8000;
const LIGNE_MAX = 1_000_000;
const BLOC = /^l([1-9]\d*)(?:-([1-9]\d*))?$/;

export type RepereBloc = {
  id: string;
  ancre?: string | null;
};

export type BlocsNormalises =
  | { ok: true; stocke: string; ids: string[] }
  | { ok: false; erreur: string };

function ligne(texte: string): number | null {
  if (texte.length > 7) return null;
  const valeur = Number(texte);
  if (!Number.isInteger(valeur) || valeur < 1 || valeur > LIGNE_MAX) return null;
  return valeur;
}

/** Vrai pour `l12` ou `l13-17` (fin après le début, sans zéro de tête). */
export function blocValide(jeton: string): boolean {
  const m = BLOC.exec(jeton);
  if (!m) return false;
  const debut = ligne(m[1]!);
  if (debut === null) return false;
  if (m[2] === undefined) return true;
  const fin = ligne(m[2]);
  return fin !== null && fin > debut;
}

function jetonsDe(valeur: string | readonly string[]): string[] {
  const bruts = typeof valeur === "string" ? [valeur] : valeur;
  const jetons: string[] = [];
  for (const item of bruts) {
    if (typeof item !== "string") return [];
    for (const jeton of item.split(/\s+/)) {
      if (jeton) jetons.push(jeton);
    }
  }
  return jetons;
}

/**
 * Chaîne canonique et liste d'ids. Doublons retirés, ordre conservé.
 * Une saisie vide est valide (la question ne vise pas de bloc).
 */
export function normaliserBlocs(valeur: string | readonly string[] | null | undefined): BlocsNormalises {
  if (valeur == null || valeur === "") return { ok: true, stocke: "", ids: [] };
  if (typeof valeur !== "string" && !Array.isArray(valeur)) {
    return { ok: false, erreur: "Identifiant de bloc invalide." };
  }
  const jetons = jetonsDe(valeur);
  if (typeof valeur !== "string" && valeur.some((item) => typeof item !== "string")) {
    return { ok: false, erreur: "Identifiant de bloc invalide." };
  }
  const ids: string[] = [];
  for (const jeton of jetons) {
    if (!blocValide(jeton)) return { ok: false, erreur: "Identifiant de bloc invalide." };
    if (!ids.includes(jeton)) ids.push(jeton);
  }
  if (ids.length > BLOCS_MAX_NOMBRE) {
    return { ok: false, erreur: `Trop de blocs (${BLOCS_MAX_NOMBRE} au plus).` };
  }
  const stocke = ids.join(" ");
  if (stocke.length > BLOCS_MAX) {
    return { ok: false, erreur: `Référence de blocs trop longue (${BLOCS_MAX} caractères au plus).` };
  }
  return { ok: true, stocke, ids };
}

/** Message d'erreur, ou null si la saisie peut partir. */
export function erreurBlocs(valeur: string | readonly string[] | null | undefined): string | null {
  const resultat = normaliserBlocs(valeur);
  return resultat.ok ? null : resultat.erreur;
}

function libelleUn(id: string): string {
  const m = BLOC.exec(id);
  if (!m) return id;
  if (!m[2]) return `ligne ${m[1]}`;
  return `lignes ${m[1]} à ${m[2]}`;
}

/** Libellé court pour le fil et la barre. Au-delà de 8 blocs, on ne liste plus les lignes. */
export function libelleBlocs(ids: readonly string[]): string {
  if (ids.length === 0) return "";
  if (ids.length > 8) return `${ids.length} blocs`;
  return ids.map((id) => libelleUn(id)).join(", ");
}

/**
 * Ancre du dernier titre situé sur ou avant le premier bloc choisi.
 * Le premier id absent des repères ne rattache rien.
 */
export function ancreDeLaSelection(reperes: readonly RepereBloc[], ids: readonly string[]): string | null {
  const premier = ids[0];
  if (!premier) return null;
  let courante: string | null = null;
  for (const repere of reperes) {
    const ancre = repere.ancre?.trim() ?? "";
    if (ancre) courante = ancre;
    if (repere.id === premier) return courante;
  }
  return null;
}

/** Ids renvoyés par l'API, ou liste vide si le champ est absent ou illisible. */
export function blocsDuFil(valeur: unknown): string[] {
  if (!Array.isArray(valeur)) return [];
  const textes = valeur.filter((item): item is string => typeof item === "string");
  if (textes.length !== valeur.length) return [];
  const resultat = normaliserBlocs(textes);
  return resultat.ok ? resultat.ids : [];
}
