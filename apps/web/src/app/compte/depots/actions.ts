"use server";

import { redirect } from "next/navigation";

import { erreurSaisieDepot, hrefDepot, messageDepot } from "@/lib/depots";
import { entetesInternes, origineApi } from "@/lib/origine";
import { jetonAcces } from "@/lib/session";

export type EtatDepot = {
  erreur?: string;
  saisie?: { slug?: string; contenu?: string };
};

export async function deposerCopie(_etat: EtatDepot, form: FormData): Promise<EtatDepot> {
  const slug = String(form.get("epreuve") ?? "").trim();
  const contenu = String(form.get("contenu") ?? "");
  const voie = String(form.get("voie") ?? "ia").trim().toLowerCase();
  const brut = form.get("fichier");
  const fichier = brut instanceof File && brut.size > 0 ? brut : null;
  const saisie = { slug, contenu };
  if (voie === "expert") {
    return {
      erreur: "La correction par un expert humain arrive bientôt. Choisissez la voie IA.",
      saisie,
    };
  }
  const invalide = erreurSaisieDepot({
    slug,
    contenu,
    fichier: fichier ? { size: fichier.size, name: fichier.name } : null,
  });
  if (invalide) return { erreur: invalide, saisie };

  const access = await jetonAcces();
  if (!access) redirect("/compte/connexion");

  const corps = new FormData();
  corps.set("epreuve_slug", slug);
  corps.set("voie", "ia");
  if (fichier) corps.set("fichier", fichier, fichier.name);
  else corps.set("contenu", contenu.trim());

  const entetes = entetesInternes({ Authorization: `Bearer ${access}` });
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/catalog/depots/`, {
      method: "POST",
      headers: entetes,
      body: corps,
      cache: "no-store",
    });
  } catch {
    return { erreur: "Le dépôt n'a pas abouti. Réessayez.", saisie };
  }
  if (!reponse.ok) {
    const json = await reponse.json().catch(() => null);
    if (reponse.status === 401) {
      return { erreur: "Session expirée : reconnectez-vous.", saisie };
    }
    if (reponse.status === 429) {
      return { erreur: "Trop de dépôts d'affilée : réessayez dans une minute.", saisie };
    }
    return { erreur: messageDepot(json, "Dépôt refusé."), saisie };
  }
  const donnees = (await reponse.json().catch(() => null)) as { id?: unknown } | null;
  const id = donnees?.id;
  if (typeof id !== "number" || !Number.isSafeInteger(id) || id <= 0) {
    return { erreur: "Réponse incomplète.", saisie };
  }
  redirect(hrefDepot(id));
}
