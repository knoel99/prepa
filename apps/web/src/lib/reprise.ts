/**
 * Reprises des appels BFF → API pendant le basculement Render.
 *
 * Au déploiement, l'ancienne instance est vidée pendant que la sonde de la
 * nouvelle répond déjà 200. Le proxy renvoie alors 502/503/504, ou la socket
 * keep-alive est coupée. Ce n'est pas un mot de passe faux, ni une session
 * à effacer.
 */

const STATUTS_A_REPRENDRE = new Set([500, 502, 503, 504]);

const DELAIS_MS = [150, 400];

export type InitInterne = RequestInit & {
  next?: { revalidate?: number | false };
};

export function statutAReprendre(statut: number): boolean {
  return STATUTS_A_REPRENDRE.has(statut);
}

/** 401 : identifiants rejetés. Le reste n'est pas un échec de mot de passe. */
export function messageConnexion(statut: number): string | null {
  if (statut === 401) return "Identifiants invalides.";
  if (statut === 429) return "Trop de tentatives. Réessayez dans un instant.";
  if (statutAReprendre(statut)) {
    return "Le service est momentanément indisponible. Réessayez.";
  }
  return null;
}

export const MESSAGE_INDISPONIBLE = "Le service est momentanément indisponible. Réessayez.";

/**
 * Le refresh n'est vraiment refusé qu'en 401/403. Un 502 au déploiement
 * ne doit pas supprimer le cookie : le compte est encore valable.
 */
export function effacerSessionApresRafraichissement(statut: number): boolean {
  return statut === 401 || statut === 403;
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
  const { next: _omis, ...reste } = base;
  void _omis;
  return { ...reste, headers: entetes, cache: "no-store", signal };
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
