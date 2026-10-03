import type { CopieDetail } from "./types";

export type Onglet = "sujet" | "rapport" | "corrige" | "copie";

export function ongletDisponible(
  sujetUrl: string | null | undefined,
  rapportUrl: string | null | undefined,
  copies: CopieDetail[],
): Record<Onglet, boolean> {
  return {
    sujet: Boolean(sujetUrl),
    rapport: Boolean(rapportUrl),
    corrige: copies.some((c) => c.avec_rapport_jury),
    copie: copies.some((c) => !c.avec_rapport_jury),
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
