"use server";

import { executerDemandeAide, type EtatAide } from "@/lib/aideAppel";
import { erreurAide, type CibleAide } from "@/lib/aide";
import { entetesInternes, origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";
import { jetonAccesOuMotif, rafraichirJeton } from "@/lib/session";

export type { EtatAide };

function entetesAide(access: string): Headers {
  const entetes = entetesInternes({
    Authorization: `Bearer ${access}`,
    "Content-Type": "application/json",
  });
  poserSecretFront(entetes);
  return entetes;
}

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

  return executerDemandeAide({
    slug,
    cible,
    demande,
    ancre,
    jeton: await jetonAccesOuMotif(),
    relancer: rafraichirJeton,
    url: `${origineApi()}/api/catalog/ia/aide/`,
    entetes: entetesAide,
  });
}
