// Badge « Rédigé par IA » d'un corrigé.
//
// Source et auteur sont les colonnes déjà en base (`provider`, `model`) ;
// leurs noms ne sortent jamais dans le libellé.

import type { CopieDetail } from "./types.ts";

/** Mention de chaque corrigé, reprise telle quelle par la page Méthode (`lib/accueil.ts`). */
export const BADGE_IA_NON_VERIFIE = "Rédigé par IA, non vérifié";

export type ProvenanceCorrige = Pick<CopieDetail, "avec_rapport_jury" | "provider" | "model" | "nature">;

/**
 * Badge d'un corrigé écrit par IA. Un corrigé publié (brut ou guidé) l'est
 * toujours, même quand la synchronisation laisse `model` vide. Une ancienne
 * copie n'est badgée que si c'est un corrigé (rapport du jury) de source et
 * d'auteur connus ; sinon, null.
 */
export function texteBadgeIa(copie: ProvenanceCorrige): string | null {
  if (copie.nature === "corrige_brut" || copie.nature === "corrige_guide") return BADGE_IA_NON_VERIFIE;
  if (!copie.avec_rapport_jury || !copie.provider.trim() || !copie.model.trim()) return null;
  return BADGE_IA_NON_VERIFIE;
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
