import { modeAffichageCopies, corrigeOuvert } from "./copiesAffichage.ts";
import { aDesCorrigesPublies, corrigesPublies, modeCorrige } from "./corriges.ts";
import type { CopieCommentee, CopieDetail, EpreuveDetail } from "./types";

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

export type AdresseTexte =
  | { sorte: "fichier"; role: "sujet" | "rapport" | "copie" }
  | { sorte: "mode"; mode: "brut" | "guide" }
  | { sorte: "copie"; id: number }
  | { sorte: "variante"; cle: string };

/** Adresse du seul corps affiché. Discussions et prompt n'en ont pas. */
export function adresseDuDocument(
  ep: EpreuveDetail,
  actif: Onglet | null,
  mode: string | undefined,
  corrige: string | undefined,
): AdresseTexte | null {
  if (actif === "sujet") return { sorte: "fichier", role: "sujet" };
  if (actif === "rapport") return { sorte: "fichier", role: "rapport" };
  if (actif !== "corrige" && actif !== "copie") return null;
  if (aDesCorrigesPublies(ep.copies) && actif === "corrige") {
    const choisi = modeCorrige(mode, corrigesPublies(ep.copies));
    return choisi ? { sorte: "mode", mode: choisi } : null;
  }
  const variantes = ep.copies_commentees;
  if (modeAffichageCopies(variantes.length) !== "aucune") {
    const ouverte = corrigeOuvert(variantes, corrige);
    const choisie = variantes.find((item) => item.variante === ouverte);
    return choisie?.cle_md ? { sorte: "variante", cle: choisie.cle_md } : null;
  }
  const avecTexte = ep.copies.filter((copie) => copie.a_texte);
  if (avecTexte.length > 1) {
    const ouverte = corrigeOuvert(
      avecTexte.map((copie) => ({ variante: String(copie.id) })),
      corrige,
    );
    const choisie = avecTexte.find((copie) => String(copie.id) === ouverte);
    return choisie ? { sorte: "copie", id: choisie.id } : null;
  }
  if (avecTexte.length === 1) {
    const seule = avecTexte[0];
    return seule ? { sorte: "copie", id: seule.id } : null;
  }
  if (ep.has_copie_markdown) return { sorte: "fichier", role: "copie" };
  return null;
}
