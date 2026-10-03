import type { EpreuveList } from "./types";

export type ModeCopies = "aucune" | "direct" | "liste";

/** Une variante s'ouvre directement. Plusieurs sont listées, sans copie officielle. */
export function modeAffichageCopies(nombre: number): ModeCopies {
  if (nombre <= 0) return "aucune";
  if (nombre === 1) return "direct";
  return "liste";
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
