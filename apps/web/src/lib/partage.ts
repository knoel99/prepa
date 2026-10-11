export type ModePartage = "natif" | "presse-papiers";

/** Mobile avec feuille de partage : natif. Ailleurs, ou sans l'API : le lien est copié. */
export function modePartage(mobile: boolean, partageNatif: boolean): ModePartage {
  return mobile && partageNatif ? "natif" : "presse-papiers";
}
