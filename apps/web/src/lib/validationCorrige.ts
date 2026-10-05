import type { CopieDetail } from "./types";

/** Seul libellé du badge. Le mot « IA » n'y figure pas. */
export const TEXTE_BADGE_VALIDATION = "Validé";

export type ValidationFraiche = { copie_id: number; validee_le: string };

export type LigneValidation = {
  id: number;
  badge: string | null;
  action: "valider" | "annuler" | null;
};

export function texteBadgeValidation(
  validation: { validee_le?: string | null } | null | undefined,
): string | null {
  const date = validation?.validee_le;
  if (typeof date !== "string" || !date.trim()) return null;
  return TEXTE_BADGE_VALIDATION;
}

/**
 * Lignes à afficher sur l'onglet Corrigés.
 * Sans validation et sans rôle vérifié : rien. Aucune phrase de relecteur.
 */
export function lignesValidation(
  copies: Pick<CopieDetail, "id" | "avec_rapport_jury" | "validation">[],
  role: string | null,
): LigneValidation[] {
  const verifie = role === "verifie";
  const lignes: LigneValidation[] = [];
  for (const copie of copies) {
    if (!copie.avec_rapport_jury) continue;
    const badge = texteBadgeValidation(copie.validation);
    const action = verifie ? (badge ? "annuler" : "valider") : null;
    if (!badge && !action) continue;
    lignes.push({ id: copie.id, badge, action });
  }
  return lignes;
}

/** La liste fraîche (sans cache) remplace le champ éventuellement périmé du détail. */
export function appliquerValidations<T extends { id: number }>(
  copies: T[],
  fraiches: ValidationFraiche[],
): (T & { validation: { validee_le: string } | null })[] {
  const parId = new Map(fraiches.map((ligne) => [ligne.copie_id, ligne.validee_le]));
  return copies.map((copie) => {
    const date = parId.get(copie.id);
    return { ...copie, validation: date ? { validee_le: date } : null };
  });
}
