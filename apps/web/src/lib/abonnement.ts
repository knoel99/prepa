import { IDS_FORFAIT, type IdForfait } from "@/config/forfaits";

import { entetesInternes, origineApi } from "./origine";
import { jetonAccesSansRafraichir } from "./session";

export type EtatAbonnement = {
  forfait: IdForfait;
  statut: string;
  portail: boolean;
};

/** Le secret reste sur l'API. Ici, seulement le drapeau qui allume les boutons. */
export async function paiementOuvert(): Promise<boolean> {
  try {
    const reponse = await fetch(`${origineApi()}/api/stripe/disponibilite/`, {
      headers: entetesInternes(),
      cache: "no-store",
    });
    if (!reponse.ok) return false;
    const brut = (await reponse.json().catch(() => null)) as { actif?: unknown } | null;
    return brut?.actif === true;
  } catch {
    return false;
  }
}

function estForfait(valeur: unknown): valeur is IdForfait {
  return typeof valeur === "string" && (IDS_FORFAIT as readonly string[]).includes(valeur);
}

export async function lireAbonnement(): Promise<EtatAbonnement | null> {
  const access = await jetonAccesSansRafraichir();
  if (!access) return null;
  try {
    const reponse = await fetch(`${origineApi()}/api/auth/abonnement/`, {
      headers: entetesInternes({ Authorization: `Bearer ${access}` }),
      cache: "no-store",
    });
    if (!reponse.ok) return null;
    const brut = (await reponse.json()) as {
      forfait?: unknown;
      statut?: unknown;
      portail?: unknown;
    };
    if (!estForfait(brut.forfait)) return null;
    return {
      forfait: brut.forfait,
      statut: typeof brut.statut === "string" ? brut.statut : "aucun",
      portail: brut.portail === true,
    };
  } catch {
    return null;
  }
}
