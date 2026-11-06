// Badge « Rédigé par IA » d'un corrigé (issue #227).
//
// Source et auteur sont les colonnes déjà en base (`provider`, `model`).
// La date est `validation.validee_le`. Rien n'est ajouté, rien n'est inventé :
// sans date, le badge dit « non vérifié ». Les noms de source et d'auteur
// ne sortent jamais dans le libellé.

import { hrefDiscussions } from "./discussions.ts";
import type { CopieDetail } from "./types.ts";

/** Mention par défaut, reprise telle quelle par l'accueil (`lib/accueil.ts`). */
export const BADGE_IA_NON_VERIFIE = "Rédigé par IA, non vérifié";

export type ProvenanceCorrige = Pick<
  CopieDetail,
  "avec_rapport_jury" | "provider" | "model" | "validation" | "nature"
>;

/** Date de vérification déjà enregistrée, en français, sans heure. */
export function dateVerification(iso: string): string | null {
  const propre = iso.trim();
  if (!propre) return null;
  const date = new Date(propre);
  if (Number.isNaN(date.getTime())) return null;
  return new Intl.DateTimeFormat("fr-FR", {
    timeZone: "Europe/Paris",
    day: "numeric",
    month: "long",
    year: "numeric",
  }).format(date);
}

/**
 * Badge d'un corrigé écrit par IA. Null pour une copie qui n'est pas un
 * corrigé, et pour un corrigé humain (source ou auteur vide).
 */
export function texteBadgeIa(copie: ProvenanceCorrige): string | null {
  const corrigePublie = copie.nature === "corrige_brut" || copie.nature === "corrige_guide";
  if (!copie.avec_rapport_jury && !corrigePublie) return null;
  if (!copie.provider.trim() || !copie.model.trim()) return null;
  const brut = copie.validation?.validee_le;
  const date = typeof brut === "string" ? dateVerification(brut) : null;
  if (!date) return BADGE_IA_NON_VERIFIE;
  return `Rédigé par IA, vérifié le ${date}`;
}

/**
 * Fichier affiché : le badge de la ligne dont la source est exactement
 * le nom de variante. Sans cette correspondance, pas de badge.
 */
export function badgeVariante(
  variante: string | null | undefined,
  copies: readonly ProvenanceCorrige[],
): string | null {
  const nom = variante?.trim() ?? "";
  if (!nom) return null;
  const copie = copies.find((item) => item.provider === nom);
  if (!copie) return null;
  return texteBadgeIa(copie);
}

/** Fil de discussion déjà ouvert sur la fiche. Pas de formulaire nouveau. */
export function hrefSignalerErreur(slug: string): string {
  return `${hrefDiscussions(slug)}#nouveau-fil`;
}
