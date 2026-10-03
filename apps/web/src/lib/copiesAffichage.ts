import type { EpreuveList } from "./types";

export type ModeCopies = "aucune" | "direct" | "liste";

/** Une variante s'ouvre directement. Plusieurs sont listées, sans copie officielle. */
export function modeAffichageCopies(nombre: number): ModeCopies {
  if (nombre <= 0) return "aucune";
  if (nombre === 1) return "direct";
  return "liste";
}

/**
 * Variante ouverte.
 * Une seule : elle. Plusieurs : seulement celle demandée dans l'adresse.
 * Aucune demande ne désigne une copie officielle.
 */
export function varianteOuverte(
  variantes: readonly { variante: string }[],
  demandee: string | undefined,
): string | null {
  if (variantes.length === 1) return variantes[0]?.variante ?? null;
  if (!demandee) return null;
  return variantes.some((item) => item.variante === demandee) ? demandee : null;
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
): "Copie commentée" | null {
  const presente =
    ep.copies_commentees.length > 0 ||
    ep.has_corrige ||
    ep.nb_copies > 0 ||
    ep.has_copie_markdown ||
    ep.has_copie_pdf;
  return presente ? "Copie commentée" : null;
}
