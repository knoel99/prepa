/**
 * Limiteur de débit du serveur MCP, en mémoire du processus (fenêtre glissante).
 *
 * L'API Django limite par adresse IP, mais elle ne voit que le front : tous les
 * appels MCP lui arrivent de la même adresse. Le plafond se pose donc ici, par
 * client. Un seul processus Next sert le site : pas d'état partagé nécessaire.
 */

export const FENETRE_MS = 60_000;
export const MAX_PAR_FENETRE = 60;
const MAX_CLES = 5_000;

export type Verdict = { autorise: true } | { autorise: false; reessayerDansS: number };

export class Limiteur {
  private readonly appels = new Map<string, number[]>();

  private readonly max: number;
  private readonly fenetreMs: number;

  constructor(max: number = MAX_PAR_FENETRE, fenetreMs: number = FENETRE_MS) {
    this.max = max;
    this.fenetreMs = fenetreMs;
  }

  verifier(cle: string, maintenant: number = Date.now()): Verdict {
    const debut = maintenant - this.fenetreMs;
    const recents = (this.appels.get(cle) ?? []).filter((t) => t > debut);
    if (recents.length >= this.max) {
      this.appels.set(cle, recents);
      const plusAncien = recents[0] ?? maintenant;
      return {
        autorise: false,
        reessayerDansS: Math.max(1, Math.ceil((plusAncien + this.fenetreMs - maintenant) / 1000)),
      };
    }
    recents.push(maintenant);
    this.appels.set(cle, recents);
    if (this.appels.size > MAX_CLES) this.purger(debut);
    return { autorise: true };
  }

  private purger(debut: number): void {
    for (const [cle, temps] of this.appels) {
      if (temps.every((t) => t <= debut)) this.appels.delete(cle);
    }
    // Toujours trop de clés actives : on oublie les plus anciennes plutôt que de grossir.
    while (this.appels.size > MAX_CLES) {
      const premiere = this.appels.keys().next().value;
      if (premiere === undefined) break;
      this.appels.delete(premiere);
    }
  }
}

/** Client vu par le proxy de Render : premier élément de X-Forwarded-For. */
export function cleClient(entetes: Headers): string {
  const transmis = entetes.get("x-forwarded-for")?.split(",")[0]?.trim();
  return transmis || entetes.get("x-real-ip")?.trim() || "inconnu";
}
