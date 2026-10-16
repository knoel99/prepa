import { lireReponse, type CibleAide } from "./aide.ts";
import { messageErreurApi } from "./discussions.ts";

export type EtatAide = {
  erreur?: string;
  reponse?: string;
  modele?: string;
};

/** Jeton encore accepté, ou raison pour laquelle l'appel d'aide ne part pas. */
export type JetonDemande =
  | { ok: true; access: string }
  | { ok: false; motif: "absent" | "expire" | "indisponible" };

export const DELAI_AIDE_MS = 30_000;

export const MESSAGE_ABSENT = "Connectez-vous pour demander une explication.";
export const MESSAGE_SESSION = "Session expirée : reconnectez-vous.";
export const MESSAGE_DELAI = "L'aide n'a pas répondu à temps. Réessayez.";
export const MESSAGE_INDISPONIBLE = "L'aide n'a pas répondu. Réessayez.";
export const MESSAGE_QUOTA = "Vous avez atteint votre quota pour aujourd'hui. Revenez demain.";

const MESSAGE_MINUTE = "Trop de demandes d'aide : réessayez dans une minute.";
const MESSAGE_ECHEC = "L'explication n'a pas pu être produite.";

class DelaiDepasse extends Error {
  constructor() {
    super("délai");
    this.name = "DelaiDepasse";
  }
}

async function abandonner(reponse: Response): Promise<void> {
  if (reponse.bodyUsed) return;
  await reponse.body?.cancel().catch(() => undefined);
}

async function lireJson(reponse: Response): Promise<unknown> {
  try {
    return await reponse.json();
  } catch {
    await abandonner(reponse);
    return null;
  }
}

async function avecDelai(
  delaiMs: number,
  faire: (signal: AbortSignal) => Promise<Response>,
): Promise<Response> {
  const controle = new AbortController();
  const minuteur = setTimeout(() => controle.abort(), delaiMs);
  try {
    return await faire(controle.signal);
  } catch (erreur) {
    if (controle.signal.aborted) throw new DelaiDepasse();
    throw erreur;
  } finally {
    clearTimeout(minuteur);
  }
}

function messageHttp(reponse: Response, brut: unknown): EtatAide {
  if (reponse.status === 429) {
    return { erreur: messageErreurApi(brut, MESSAGE_MINUTE) };
  }
  return { erreur: messageErreurApi(brut, MESSAGE_ECHEC) };
}

/**
 * Appelle l'aide. Le jeton expiré est renouvelé une fois ; sinon l'élève
 * doit se reconnecter. L'appel est borné : un amont muet ne laisse pas
 * le formulaire en attente.
 */
export async function executerDemandeAide(params: {
  slug: string;
  cible: CibleAide;
  demande: string;
  ancre: string;
  jeton: JetonDemande;
  relancer: () => Promise<string | null>;
  url: string;
  entetes: (access: string) => Headers;
  fetchImpl?: typeof fetch;
  delaiMs?: number;
}): Promise<EtatAide> {
  const delaiMs = params.delaiMs ?? DELAI_AIDE_MS;
  const fetchImpl = params.fetchImpl ?? fetch;

  if (!params.jeton.ok) {
    if (params.jeton.motif === "expire") return { erreur: MESSAGE_SESSION };
    if (params.jeton.motif === "indisponible") return { erreur: MESSAGE_INDISPONIBLE };
    return { erreur: MESSAGE_ABSENT };
  }

  const envoyer = (access: string) =>
    avecDelai(delaiMs, (signal) =>
      fetchImpl(params.url, {
        method: "POST",
        headers: params.entetes(access),
        body: JSON.stringify({
          epreuve_slug: params.slug,
          cible: params.cible,
          ancre: params.ancre.trim(),
          demande: params.demande.trim(),
        }),
        cache: "no-store",
        signal,
      }),
    );

  let access = params.jeton.access;
  let reponse: Response;
  try {
    reponse = await envoyer(access);
  } catch (erreur) {
    if (erreur instanceof DelaiDepasse) return { erreur: MESSAGE_DELAI };
    return { erreur: MESSAGE_INDISPONIBLE };
  }

  if (reponse.status === 401) {
    await abandonner(reponse);
    const suivant = await params.relancer();
    if (!suivant) return { erreur: MESSAGE_SESSION };
    access = suivant;
    try {
      reponse = await envoyer(access);
    } catch (erreur) {
      if (erreur instanceof DelaiDepasse) return { erreur: MESSAGE_DELAI };
      return { erreur: MESSAGE_INDISPONIBLE };
    }
    if (reponse.status === 401) {
      await abandonner(reponse);
      return { erreur: MESSAGE_SESSION };
    }
  }

  const brut = await lireJson(reponse);
  if (!reponse.ok) return messageHttp(reponse, brut);
  const lue = lireReponse(brut);
  if (!lue) return { erreur: "Réponse illisible." };
  return lue;
}
