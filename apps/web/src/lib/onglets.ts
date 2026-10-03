import type { CopieDetail } from "./types";

export type Onglet = "sujet" | "rapport" | "corrige" | "copie";

/** Fichiers présents dans le store. Un booléen faux n'ouvre pas d'onglet à lui seul. */
export type StockDocuments = {
  sujetMarkdown?: boolean;
  rapportMarkdown?: boolean;
  sujetPdf?: boolean;
  rapportPdf?: boolean;
  copieMarkdown?: boolean;
  copiePdf?: boolean;
};

export function ongletDisponible(
  sujetUrl: string | null | undefined,
  rapportUrl: string | null | undefined,
  copies: CopieDetail[],
  stock: StockDocuments = {},
): Record<Onglet, boolean> {
  const corrige = copies.some((c) => c.avec_rapport_jury);
  const copieBase = copies.some((c) => !c.avec_rapport_jury);
  const copieStock = Boolean(stock.copieMarkdown) || Boolean(stock.copiePdf);
  return {
    sujet: Boolean(sujetUrl) || Boolean(stock.sujetMarkdown) || Boolean(stock.sujetPdf),
    rapport: Boolean(rapportUrl) || Boolean(stock.rapportMarkdown) || Boolean(stock.rapportPdf),
    corrige,
    // Le fichier `copies/<slug>.*` ne dit pas s'il s'agit d'un corrigé.
    // S'il y a déjà un corrigé en base, on ne fabrique pas un second onglet.
    copie: copieBase || (copieStock && !corrige),
  };
}

/** Onglet affiché. Sans demande, le corrigé passe devant : c'est la lecture. */
export function ongletActif(
  demande: string | undefined,
  dispo: Record<Onglet, boolean>,
): Onglet | null {
  const ordre: Onglet[] = ["corrige", "copie", "sujet", "rapport"];
  if (demande && dispo[demande as Onglet]) return demande as Onglet;
  return ordre.find((id) => dispo[id]) ?? null;
}
