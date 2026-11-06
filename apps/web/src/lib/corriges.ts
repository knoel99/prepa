// Corrigés publiés d'une épreuve (docs/CORRIGES.md) : brut et guidé.
//
// L'API renvoie toutes les lignes publiées dans `copies`, chacune avec sa
// `nature`. L'onglet Corrigé lit `corrige_brut` / `corrige_guide` ; l'onglet
// Copie IA garde les copies d'origine (`nature=copie`, ou absente pour une
// réponse antérieure au champ).

import type { CopieDetail, NatureCopie } from "./types.ts";

export type ModeCorrige = "brut" | "guide";

export const MODES_CORRIGE: readonly ModeCorrige[] = ["brut", "guide"];

export const LIBELLES_MODE: Record<ModeCorrige, string> = { brut: "Brut", guide: "Guidé" };

/**
 * Phrase d'usage sous la bascule (docs/CORRIGES.md, « Pourquoi deux corrigés »).
 * Partagée par la fiche (`EpreuveTabs`) et l'accueil (consigne du spécimen).
 */
export const USAGE_MODE_CORRIGE = {
  brut: "Réponses complètes dans la numérotation du sujet : pour vérifier et s'autocorriger.",
  guide:
    "Cherchez d'abord seul. En cas de blocage, ouvrez une indication, réessayez, puis seulement la solution.",
} as const satisfies Record<ModeCorrige, string>;

type AvecNature = Pick<CopieDetail, "avec_rapport_jury" | "contenu"> & { nature?: NatureCopie };

export function natureDe(copie: { nature?: NatureCopie }): NatureCopie {
  return copie.nature ?? "copie";
}

/** Copies d'origine : tout ce qui n'est pas un corrigé publié. */
export function copiesOrigine<T extends { nature?: NatureCopie }>(copies: readonly T[]): T[] {
  return copies.filter((copie) => natureDe(copie) === "copie");
}

/**
 * Le corrigé de chaque mode, ou `null`. Repli : sans corrigé brut, une
 * ancienne copie générée avec le rapport du jury tient le rôle du brut —
 * seulement quand un corrigé guidé existe (sinon l'épreuve garde
 * l'affichage historique, sans onglet Corrigé à deux modes).
 */
export function corrigesPublies<T extends AvecNature>(
  copies: readonly T[],
): Record<ModeCorrige, T | null> {
  const avecTexte = copies.filter((copie) => copie.contenu.trim());
  const guide = avecTexte.find((copie) => natureDe(copie) === "corrige_guide") ?? null;
  let brut = avecTexte.find((copie) => natureDe(copie) === "corrige_brut") ?? null;
  if (!brut && guide) {
    brut = avecTexte.find((copie) => natureDe(copie) === "copie" && copie.avec_rapport_jury) ?? null;
  }
  return { brut, guide };
}

/** Vrai si l'épreuve publie au moins un corrigé brut ou guidé. */
export function aDesCorrigesPublies(copies: readonly { nature?: NatureCopie; contenu: string }[]): boolean {
  return copies.some((copie) => natureDe(copie) !== "copie" && copie.contenu.trim() !== "");
}

/** Mode affiché : la demande si elle existe, sinon `brut`, sinon l'autre. */
export function modeCorrige(
  demande: string | undefined,
  dispo: Record<ModeCorrige, unknown>,
): ModeCorrige | null {
  if ((demande === "brut" || demande === "guide") && dispo[demande]) return demande;
  if (demande === "guide" && dispo.brut) return "brut";
  return MODES_CORRIGE.find((mode) => dispo[mode]) ?? null;
}

export function hrefModeCorrige(slug: string, mode: ModeCorrige): string {
  return `/epreuves/${slug}?doc=corrige&mode=${mode}`;
}

/** Drapeaux de fichiers d'export (`has_corrige_<mode>_<pdf|tex>` de l'API). */
export type ExportsDisponibles = {
  corrigeBrutPdf?: boolean;
  corrigeBrutTex?: boolean;
  corrigeGuidePdf?: boolean;
  corrigeGuideTex?: boolean;
};

export type LienExport = { href: string; label: string };

const NOM_MODE: Record<ModeCorrige, string> = { brut: "corrigé brut", guide: "corrigé guidé" };

/**
 * Liens « PDF » et « Source LaTeX » du mode affiché, seulement s'ils existent.
 * Même préfixe que `hrefDocument` : `/api/catalog/documents/corriges/<slug>/<mode>.<ext>`.
 */
export function exportsCorrige(
  slug: string,
  mode: ModeCorrige,
  dispo: ExportsDisponibles,
): { pdf: LienExport | null; latex: LienExport | null } {
  const suffixe = mode === "brut" ? "Brut" : "Guide";
  const base = `/api/catalog/documents/corriges/${slug}/${mode}`;
  return {
    pdf: dispo[`corrige${suffixe}Pdf`]
      ? { href: `${base}.pdf`, label: `Ouvrir le PDF du ${NOM_MODE[mode]}` }
      : null,
    latex: dispo[`corrige${suffixe}Tex`]
      ? { href: `${base}.tex`, label: `Ouvrir la source LaTeX du ${NOM_MODE[mode]}` }
      : null,
  };
}
