"use server";

import { erreurAide, lireReponse, type CibleAide } from "@/lib/aide";
import { messageErreurApi } from "@/lib/discussions";
import { entetesInternes, origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";
import { jetonAcces } from "@/lib/session";

export type EtatAide = {
  erreur?: string;
  reponse?: string;
  modele?: string;
};

const NON_CONNECTE = "Connectez-vous pour demander une explication.";

export async function demanderAide(
  slug: string,
  cible: CibleAide,
  _etat: EtatAide,
  form: FormData,
): Promise<EtatAide> {
  const demande = String(form.get("demande") ?? "");
  const ancre = String(form.get("ancre") ?? "");
  const invalide = erreurAide(cible, demande, ancre);
  if (invalide) return { erreur: invalide };

  const access = await jetonAcces();
  if (!access) return { erreur: NON_CONNECTE };

  const entetes = entetesInternes({
    Authorization: `Bearer ${access}`,
    "Content-Type": "application/json",
  });
  poserSecretFront(entetes);
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/catalog/ia/aide/`, {
      method: "POST",
      headers: entetes,
      body: JSON.stringify({
        epreuve_slug: slug,
        cible,
        ancre: ancre.trim(),
        demande: demande.trim(),
      }),
      cache: "no-store",
    });
  } catch {
    return { erreur: "L'aide n'a pas répondu. Réessayez." };
  }
  const brut = await reponse.json().catch(() => null);
  if (reponse.status === 401) return { erreur: "Session expirée : reconnectez-vous." };
  if (!reponse.ok) {
    const repli =
      reponse.status === 429
        ? "Trop de demandes d'aide : réessayez dans une minute."
        : "L'explication n'a pas pu être produite.";
    return { erreur: messageErreurApi(brut, repli) };
  }
  const lue = lireReponse(brut);
  if (!lue) return { erreur: "Réponse illisible." };
  return lue;
}
