import { effacerSessionApresRafraichissement } from "./reprise.ts";

/**
 * Issue d'un POST /api/auth/jeton/rafraichir/.
 *
 * Un 401 dont le corps reste ouvert garde la socket vers l'API. L'action
 * serveur attend alors la coupure TCP (environ 130 s) et n'affiche rien.
 * On abandonne le corps avant de toucher au cookie.
 */
export type IssueRafraichissement =
  | { ok: true; access: string; refresh?: string }
  | { ok: false; effacer: boolean };

export async function annulerCorps(reponse: Response): Promise<void> {
  if (reponse.bodyUsed) return;
  await reponse.body?.cancel().catch(() => undefined);
}

export async function issueDuRafraichissement(reponse: Response): Promise<IssueRafraichissement> {
  if (!reponse.ok) {
    await annulerCorps(reponse);
    return { ok: false, effacer: effacerSessionApresRafraichissement(reponse.status) };
  }
  try {
    const corps = (await reponse.json()) as { access?: unknown; refresh?: unknown };
    if (!corps || typeof corps.access !== "string" || !corps.access) {
      return { ok: false, effacer: true };
    }
    return {
      ok: true,
      access: corps.access,
      refresh: typeof corps.refresh === "string" ? corps.refresh : undefined,
    };
  } catch {
    await annulerCorps(reponse);
    return { ok: false, effacer: false };
  }
}
