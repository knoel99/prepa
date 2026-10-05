"use server";

import { revalidatePath } from "next/cache";

import { entetesInternes, origineApi } from "@/lib/origine";
import { effacerCookie, jetonAcces } from "@/lib/session";

export type EtatValidation = { erreur?: string };

async function messageErreur(reponse: Response, repli: string): Promise<string> {
  try {
    const corps: unknown = await reponse.json();
    if (corps && typeof corps === "object") {
      const detail = (corps as { detail?: unknown }).detail;
      if (typeof detail === "string" && detail) return detail;
    }
  } catch {
    /* corps vide */
  }
  return repli;
}

async function ecrire(
  slug: string,
  copieId: number,
  methode: "POST" | "DELETE",
  repli: string,
): Promise<EtatValidation> {
  const access = await jetonAcces();
  if (!access) {
    await effacerCookie();
    return { erreur: "Connectez-vous avec un compte vérifié." };
  }
  const reponse = await fetch(
    `${origineApi()}/api/catalog/epreuves/${encodeURIComponent(slug)}/copies/${copieId}/validation/`,
    {
      method: methode,
      headers: entetesInternes({
        "Content-Type": "application/json",
        Authorization: `Bearer ${access}`,
      }),
      cache: "no-store",
    },
  );
  if (!reponse.ok) return { erreur: await messageErreur(reponse, repli) };
  revalidatePath(`/epreuves/${slug}`);
  return {};
}

export async function validerCorrige(
  slug: string,
  copieId: number,
  _etat: EtatValidation,
  form: FormData,
): Promise<EtatValidation> {
  void form;
  return ecrire(slug, copieId, "POST", "Validation impossible.");
}

export async function annulerValidation(
  slug: string,
  copieId: number,
  _etat: EtatValidation,
  form: FormData,
): Promise<EtatValidation> {
  void form;
  return ecrire(slug, copieId, "DELETE", "Annulation impossible.");
}
