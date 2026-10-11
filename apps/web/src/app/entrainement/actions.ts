"use server";

import { redirect } from "next/navigation";

import { messageErreurApi } from "@/lib/discussions";
import { erreurDemande, lireDetail } from "@/lib/entrainement";
import { entetesInternes, origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";
import { jetonAcces } from "@/lib/session";

export type EtatSujet = { erreur?: string };

const NON_CONNECTE = "Connectez-vous pour générer un sujet d'entraînement.";

export async function genererSujet(_etat: EtatSujet, form: FormData): Promise<EtatSujet> {
  const epreuve = String(form.get("epreuve") ?? "");
  const annee = String(form.get("annee") ?? "");
  const theme = String(form.get("theme") ?? "");
  const invalide = erreurDemande(epreuve, annee, theme);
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
    reponse = await fetch(`${origineApi()}/api/catalog/entrainement/sujets/`, {
      method: "POST",
      headers: entetes,
      body: JSON.stringify({
        epreuve,
        annee: Number(annee),
        theme: theme.trim(),
      }),
      cache: "no-store",
    });
  } catch {
    return { erreur: "La génération n'a pas répondu. Réessayez." };
  }
  const brut = await reponse.json().catch(() => null);
  if (reponse.status === 401) return { erreur: "Session expirée : reconnectez-vous." };
  if (reponse.status === 429) {
    return {
      erreur: messageErreurApi(brut, "Trop de sujets d'affilée : réessayez dans une minute."),
    };
  }
  if (!reponse.ok) {
    return { erreur: messageErreurApi(brut, "Le sujet n'a pas pu être généré.") };
  }
  const sujet = lireDetail(brut);
  if (!sujet) return { erreur: "Réponse illisible." };
  redirect(`/entrainement/${sujet.slug}`);
}
