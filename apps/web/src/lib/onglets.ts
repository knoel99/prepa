import { corrigeOuvert } from "./copiesAffichage.ts";
import { aDesCorrigesPublies, corrigesPublies, modeCorrige } from "./corriges.ts";
import type { EpreuveDetail } from "./types";

export type Onglet = "sujet" | "rapport" | "corrige" | "copie";

/** Champs du détail qui décident des onglets. */
export type DocumentsEpreuve = Pick<
  EpreuveDetail,
  | "sujet_url"
  | "rapport_url"
  | "has_sujet_markdown"
  | "has_sujet_pdf"
  | "has_rapport_markdown"
  | "has_rapport_pdf"
  | "copies"
  | "copies_commentees"
>;

/** Lien « Source LaTeX » de l'onglet Sujet, seulement si la transcription existe. */
export function sourceLatexSujet(
  ep: Pick<EpreuveDetail, "slug" | "has_sujet_tex">,
): { href: string; label: string } | null {
  if (!ep.has_sujet_tex) return null;
  return {
    href: `/api/catalog/documents/annales/${ep.slug}/sujet.tex`,
    label: "Ouvrir la source LaTeX du sujet (transcription)",
  };
}

/**
 * Onglets d'une fiche. Corrigés brut / guidé publiés : un seul onglet « Corrigé IA »
 * à deux modes, sans la copie d'origine. Sinon, les anciennes copies s'affichent
 * par leurs variantes enregistrées (`copies_commentees`) : sans variante, rien à lire.
 */
export function ongletDisponible(ep: DocumentsEpreuve): Record<Onglet, boolean> {
  const base = {
    sujet: Boolean(ep.sujet_url) || ep.has_sujet_markdown || ep.has_sujet_pdf,
    rapport: Boolean(ep.rapport_url) || ep.has_rapport_markdown || ep.has_rapport_pdf,
  };
  if (aDesCorrigesPublies(ep.copies)) return { ...base, corrige: true, copie: false };
  const variantes = ep.copies_commentees.length > 0;
  return {
    ...base,
    corrige: variantes && ep.copies.some((c) => c.avec_rapport_jury),
    copie: variantes,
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
  | { sorte: "fichier"; role: "sujet" | "rapport" }
  | { sorte: "mode"; mode: "brut" | "guide" }
  | { sorte: "variante"; cle: string };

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
  const ouverte = corrigeOuvert(variantes, corrige);
  const choisie = variantes.find((item) => item.variante === ouverte);
  return choisie?.cle_md ? { sorte: "variante", cle: choisie.cle_md } : null;
}
