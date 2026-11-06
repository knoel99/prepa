import { aDesCorrigesPublies } from "./corriges.ts";
import type { CopieCommentee, CopieDetail } from "./types";

export type Onglet = "sujet" | "rapport" | "corrige" | "copie";

/** Fichiers présents dans le store. Un booléen faux n'ouvre pas d'onglet à lui seul. */
export type StockDocuments = {
  sujetMarkdown?: boolean;
  rapportMarkdown?: boolean;
  sujetPdf?: boolean;
  rapportPdf?: boolean;
  copieMarkdown?: boolean;
  copiePdf?: boolean;
  /** Exports PDF et LaTeX des corrigés publiés, par mode. */
  corrigeBrutPdf?: boolean;
  corrigeBrutTex?: boolean;
  corrigeGuidePdf?: boolean;
  corrigeGuideTex?: boolean;
  /** Source LaTeX du sujet (transcription), lien discret à côté du PDF officiel. */
  sujetTex?: boolean;
};

/** Lien « Source LaTeX » de l'onglet Sujet, seulement si la transcription existe. */
export function sourceLatexSujet(
  slug: string,
  stock: StockDocuments,
): { href: string; label: string } | null {
  if (!stock.sujetTex) return null;
  return {
    href: `/api/catalog/documents/annales/${slug}/sujet.tex`,
    label: "Ouvrir la source LaTeX du sujet (transcription)",
  };
}

export function ongletDisponible(
  sujetUrl: string | null | undefined,
  rapportUrl: string | null | undefined,
  copies: CopieDetail[],
  stock: StockDocuments = {},
  copiesCommentees: Pick<CopieCommentee, "variante">[] = [],
): Record<Onglet, boolean> {
  const copieStock = Boolean(stock.copieMarkdown) || Boolean(stock.copiePdf);
  const enregistrees = copiesCommentees.length > 0;
  const base = {
    sujet: Boolean(sujetUrl) || Boolean(stock.sujetMarkdown) || Boolean(stock.sujetPdf),
    rapport: Boolean(rapportUrl) || Boolean(stock.rapportMarkdown) || Boolean(stock.rapportPdf),
  };
  if (aDesCorrigesPublies(copies)) {
    // Corrigés brut / guidé publiés : un seul onglet « Corrigé IA » à deux modes.
    // L'ancienne copie d'origine faisait doublon : plus d'onglet Copie IA.
    return { ...base, corrige: true, copie: false };
  }
  const corrige = copies.some((c) => c.avec_rapport_jury);
  const copieBase = copies.some((c) => !c.avec_rapport_jury);
  return {
    ...base,
    corrige,
    // La clé plate ne dit pas s'il s'agit d'un corrigé : pas de second onglet.
    // Les variantes enregistrées, elles, s'affichent toutes sous l'onglet Corrigés.
    copie: copieBase || enregistrees || (copieStock && !corrige),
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
