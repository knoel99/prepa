/**
 * Reprises des lectures du serveur Next vers l'API pendant le basculement Render.
 *
 * Au déploiement, l'ancienne instance est vidée pendant que la sonde de la
 * nouvelle répond déjà 200. Le proxy renvoie alors 502/503/504, ou la socket
 * keep-alive est coupée : on réessaie.
 */

const STATUTS_A_REPRENDRE = new Set([500, 502, 503, 504]);

const DELAIS_MS = [150, 400];

export type InitInterne = RequestInit & {
  next?: { revalidate?: number | false };
};

export function statutAReprendre(statut: number): boolean {
  return STATUTS_A_REPRENDRE.has(statut);
}

function reprendreErreur(erreur: unknown, parent: AbortSignal | null | undefined): boolean {
  if (!(erreur instanceof Error)) return false;
  // Le caller a annulé : on ne reprend pas. Un délai interne, si.
  if (erreur.name === "AbortError") return !parent?.aborted;
  return true;
}

function pause(ms: number): Promise<void> {
  return new Promise((resoudre) => {
    setTimeout(resoudre, ms);
  });
}

function signalPour(delaiMs: number | undefined, parent: AbortSignal | null | undefined): AbortSignal | undefined {
  const delai = delaiMs ? AbortSignal.timeout(delaiMs) : undefined;
  if (parent && delai) return AbortSignal.any([parent, delai]);
  return delai ?? parent ?? undefined;
}

function preparer(init: InitInterne | undefined, essai: number, delaiMs: number | undefined): InitInterne {
  const base = init ?? {};
  const signal = signalPour(delaiMs, base.signal);
  if (essai === 0) {
    return signal ? { ...base, signal } : { ...base };
  }
  const entetes = new Headers(base.headers);
  entetes.set("x-bellecopie-tentative", String(essai + 1));
  // La reprise garde l'option de cache de l'appel : un `no-store` imposé rendrait
  // dynamique une page prérendue (build sans API, page régénérée par ISR).
  return { ...base, headers: entetes, signal };
}

export async function fetchAvecReprise(
  url: string,
  init?: InitInterne,
  options?: {
    tentatives?: number;
    delaiMs?: number;
    attendre?: (ms: number) => Promise<void>;
    fetchImpl?: (entree: string, init?: InitInterne) => Promise<Response>;
  },
): Promise<Response> {
  const tentatives = options?.tentatives ?? 3;
  const attendre = options?.attendre ?? pause;
  const faire = options?.fetchImpl ?? fetch;
  let derniere: unknown;
  for (let essai = 0; essai < tentatives; essai += 1) {
    const dernier = essai === tentatives - 1;
    try {
      const reponse = await faire(url, preparer(init, essai, options?.delaiMs));
      if (!statutAReprendre(reponse.status) || dernier) return reponse;
      await reponse.body?.cancel()?.catch(() => undefined);
    } catch (erreur) {
      derniere = erreur;
      if (dernier || !reprendreErreur(erreur, init?.signal)) throw erreur;
    }
    await attendre(DELAIS_MS[Math.min(essai, DELAIS_MS.length - 1)] ?? 400);
  }
  throw derniere instanceof Error ? derniere : new Error("appel interrompu");
}
