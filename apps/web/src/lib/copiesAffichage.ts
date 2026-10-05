import type { EpreuveList } from "./types";

export type ModeCopies = "aucune" | "direct" | "liste";

/** Un fichier s'ouvre seul, sans sélecteur. Plusieurs : sélecteur + un corrigé ouvert. */
export function modeAffichageCopies(nombre: number): ModeCopies {
  if (nombre <= 0) return "aucune";
  if (nombre === 1) return "direct";
  return "liste";
}

/** Date lisible dans le nom du fichier (`2026-10-05`, `20261005`), sinon null. */
function dateDuNom(nom: string): string | null {
  const m = nom.match(/(?:^|\D)(20\d{2})-?(0[1-9]|1[0-2])-?(0[1-9]|[12]\d|3[01])(?!\d)/);
  return m ? `${m[1]}${m[2]}${m[3]}` : null;
}

/**
 * Corrigé ouvert sans demande : le plus récent si les noms portent une date,
 * sinon le premier (ordre de l'API, déjà trié).
 */
export function corrigeParDefaut(variantes: readonly { variante: string }[]): string | null {
  let choisi: string | null = null;
  let plusRecente = "";
  for (const { variante } of variantes) {
    const date = dateDuNom(variante);
    if (date && date > plusRecente) {
      plusRecente = date;
      choisi = variante;
    }
  }
  return choisi ?? variantes[0]?.variante ?? null;
}

/**
 * Corrigé ouvert (`?corrige=<stem>`). Une demande inconnue ou absente
 * ouvre le corrigé par défaut : la fiche n'est jamais vide.
 */
export function corrigeOuvert(
  variantes: readonly { variante: string }[],
  demande: string | undefined,
): string | null {
  if (demande && variantes.some((item) => item.variante === demande)) return demande;
  return corrigeParDefaut(variantes);
}

/** Adresse d'un corrigé. `doc=copie` ne change pas. */
export function hrefCorrige(slug: string, stem: string): string {
  return `/epreuves/${slug}?doc=copie&corrige=${encodeURIComponent(stem)}`;
}

/** Un seul libellé de catalogue, quelles que soient les variantes. */
export function etiquetteCopieCommentee(
  ep: Pick<
    EpreuveList,
    | "copies_commentees"
    | "nb_copies"
    | "has_corrige"
    | "has_copie_markdown"
    | "has_copie_pdf"
  >,
): "Corrigés" | null {
  const presente =
    ep.copies_commentees.length > 0 ||
    ep.has_corrige ||
    ep.nb_copies > 0 ||
    ep.has_copie_markdown ||
    ep.has_copie_pdf;
  return presente ? "Corrigés" : null;
}
