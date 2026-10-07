"use server";

import { refresh } from "next/cache";
import { redirect } from "next/navigation";

import { destinationApresCompte } from "@/lib/entrainement";
import { entetesInternes, origineApi } from "@/lib/origine";
import { MESSAGE_INDISPONIBLE, fetchAvecReprise, messageConnexion } from "@/lib/reprise";
import {
  effacerCookie,
  jetonAcces,
  lireSessionPublique,
  poserSession,
  revoquerRefresh,
} from "@/lib/session";

export type EtatFormulaire = { erreur?: string; info?: string };

async function messageErreur(reponse: Response, repli: string): Promise<string> {
  try {
    const corps: unknown = await reponse.json();
    if (corps && typeof corps === "object") {
      const obj = corps as Record<string, unknown>;
      if (typeof obj.detail === "string" && obj.detail) return obj.detail;
      for (const valeur of Object.values(obj)) {
        if (typeof valeur === "string" && valeur) return valeur;
        if (Array.isArray(valeur) && typeof valeur[0] === "string") return valeur[0];
      }
    }
  } catch {
    /* corps vide ou non JSON */
  }
  return repli;
}

async function obtenirJeton(email: string, password: string): Promise<EtatFormulaire | undefined> {
  let reponse: Response;
  try {
    reponse = await fetchAvecReprise(`${origineApi()}/api/auth/jeton/`, {
      method: "POST",
      headers: entetesInternes({ "Content-Type": "application/json" }),
      body: JSON.stringify({ email, password }),
      cache: "no-store",
    }, { delaiMs: 20_000 });
  } catch {
    return { erreur: MESSAGE_INDISPONIBLE };
  }
  if (!reponse.ok) {
    // 401 seulement : un 502 de bascule n'est pas un mot de passe faux.
    const immediat = messageConnexion(reponse.status);
    if (immediat) return { erreur: immediat };
    return { erreur: await messageErreur(reponse, "Connexion impossible.") };
  }
  const corps = (await reponse.json()) as { access?: string; refresh?: string };
  if (!corps.access || !corps.refresh) return { erreur: "Réponse d'authentification incomplète." };
  await poserSession({ access: corps.access, refresh: corps.refresh });
  return undefined;
}

export async function connecter(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const email = String(form.get("email") ?? "").trim();
  const password = String(form.get("password") ?? "");
  if (!email || !password) return { erreur: "Indiquez l'e-mail et le mot de passe." };
  const echec = await obtenirJeton(email, password);
  if (echec) return echec;
  redirect(destinationApresCompte(String(form.get("ensuite") ?? "")));
}

export async function inscrire(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const email = String(form.get("email") ?? "").trim();
  const password = String(form.get("password") ?? "");
  const confirmation = String(form.get("confirmation") ?? "");
  if (form.get("quinze") !== "oui") {
    return { erreur: "Le service ne s'adresse pas aux moins de 15 ans." };
  }
  if (!email || !password) return { erreur: "Indiquez l'e-mail et le mot de passe." };
  if (password !== confirmation) return { erreur: "Les deux mots de passe diffèrent." };

  const cree = await fetch(`${origineApi()}/api/auth/inscription/`, {
    method: "POST",
    headers: entetesInternes({ "Content-Type": "application/json" }),
    body: JSON.stringify({ email, password }),
    cache: "no-store",
  });
  if (!cree.ok) {
    return { erreur: await messageErreur(cree, "Inscription impossible.") };
  }
  const echec = await obtenirJeton(email, password);
  if (echec) {
    return { erreur: "Compte créé. La connexion a échoué : réessayez depuis le formulaire." };
  }
  redirect(destinationApresCompte(String(form.get("ensuite") ?? "")));
}

export async function demanderVerification(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  void form;
  const access = await jetonAcces();
  if (!access) {
    await effacerCookie();
    redirect("/compte/connexion");
  }
  const reponse = await fetch(`${origineApi()}/api/auth/verification-email/`, {
    method: "POST",
    headers: entetesInternes({
      "Content-Type": "application/json",
      Authorization: `Bearer ${access}`,
    }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Envoi du lien impossible.") };
  }
  const corps = (await reponse.json()) as { detail?: unknown };
  return {
    info: typeof corps.detail === "string" ? corps.detail : "Lien de confirmation envoyé.",
  };
}

export async function confirmerAdresse(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const jeton = String(form.get("jeton") ?? "").trim();
  if (!jeton) return { erreur: "Ce lien de confirmation est incomplet." };
  const access = await jetonAcces();
  const entetes = entetesInternes({ "Content-Type": "application/json" });
  if (access) entetes.set("Authorization", `Bearer ${access}`);
  const reponse = await fetch(`${origineApi()}/api/auth/verification-email/confirmer/`, {
    method: "POST",
    headers: entetes,
    body: JSON.stringify({ jeton }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Confirmation impossible.") };
  }
  const corps = (await reponse.json()) as {
    access?: string;
    refresh?: string;
    mot_de_passe?: boolean;
  };
  if (corps.access && corps.refresh) {
    await poserSession({
      access: corps.access,
      refresh: corps.refresh,
      motDePasse: typeof corps.mot_de_passe === "boolean" ? corps.mot_de_passe : true,
    });
  }
  redirect("/compte?confirme=1");
}

export async function demanderReinitialisation(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const email = String(form.get("email") ?? "").trim();
  if (!email) return { erreur: "Indiquez l'adresse e-mail du compte." };
  const reponse = await fetch(`${origineApi()}/api/auth/mot-de-passe/oublie/`, {
    method: "POST",
    headers: entetesInternes({ "Content-Type": "application/json" }),
    body: JSON.stringify({ email }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Envoi du lien impossible.") };
  }
  const corps = (await reponse.json()) as { detail?: unknown };
  return {
    info:
      typeof corps.detail === "string"
        ? corps.detail
        : "Si un compte avec mot de passe correspond à cette adresse, un lien a été envoyé.",
  };
}

export async function reinitialiserMotDePasse(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const jeton = String(form.get("jeton") ?? "").trim();
  const password = String(form.get("password") ?? "");
  const confirmation = String(form.get("confirmation") ?? "");
  if (!jeton) return { erreur: "Ce lien de réinitialisation est incomplet." };
  if (!password) return { erreur: "Indiquez le nouveau mot de passe." };
  if (password !== confirmation) return { erreur: "Les deux mots de passe diffèrent." };
  const reponse = await fetch(`${origineApi()}/api/auth/mot-de-passe/reinitialiser/`, {
    method: "POST",
    headers: entetesInternes({ "Content-Type": "application/json" }),
    body: JSON.stringify({ jeton, password, confirmation }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Réinitialisation impossible.") };
  }
  const corps = (await reponse.json()) as { id?: unknown };
  const session = await lireSessionPublique();
  if (session && corps.id === session.id) await effacerCookie();
  redirect("/compte/connexion?reinitialise=1");
}

export async function changerMotDePasse(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const password = String(form.get("password") ?? "");
  const nouveau = String(form.get("nouveau") ?? "");
  const confirmation = String(form.get("confirmation") ?? "");
  if (!password) return { erreur: "Indiquez le mot de passe actuel." };
  if (!nouveau) return { erreur: "Indiquez le nouveau mot de passe." };
  if (nouveau !== confirmation) return { erreur: "Les deux mots de passe diffèrent." };
  const access = await jetonAcces();
  if (!access) {
    await effacerCookie();
    redirect("/compte/connexion");
  }
  const reponse = await fetch(`${origineApi()}/api/auth/mot-de-passe/`, {
    method: "POST",
    headers: entetesInternes({
      "Content-Type": "application/json",
      Authorization: `Bearer ${access}`,
    }),
    body: JSON.stringify({ password, nouveau, confirmation }),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Changement impossible.") };
  }
  const corps = (await reponse.json()) as {
    detail?: unknown;
    access?: string;
    refresh?: string;
    mot_de_passe?: boolean;
  };
  if (corps.access && corps.refresh) {
    await poserSession({
      access: corps.access,
      refresh: corps.refresh,
      motDePasse: corps.mot_de_passe !== false,
    });
  }
  return {
    info: typeof corps.detail === "string" ? corps.detail : "Mot de passe mis à jour.",
  };
}

export async function deconnecter(): Promise<void> {
  await revoquerRefresh();
  await effacerCookie();
  // Déjà sur /compte : redirect() vers la même adresse rejette l'action
  // (NEXT_REDIRECT) et le routeur peut garder l'arbre connecté. Il faut alors
  // un second clic. refresh() réapplique le rendu anonyme dans cette réponse.
  refresh();
}

export async function supprimerCompte(
  _etat: EtatFormulaire,
  form: FormData,
): Promise<EtatFormulaire> {
  const password = String(form.get("password") ?? "");
  const confirmation = String(form.get("confirmation") ?? "");
  const access = await jetonAcces();
  if (!access) {
    await effacerCookie();
    redirect("/compte");
  }
  const corps =
    confirmation === "supprimer" ? { confirmation: "supprimer" } : { password };
  if (confirmation !== "supprimer" && !password) {
    return { erreur: "Indiquez le mot de passe pour supprimer le compte." };
  }
  const reponse = await fetch(`${origineApi()}/api/auth/compte/`, {
    method: "DELETE",
    headers: entetesInternes({
      "Content-Type": "application/json",
      Authorization: `Bearer ${access}`,
    }),
    body: JSON.stringify(corps),
    cache: "no-store",
  });
  if (!reponse.ok) {
    return { erreur: await messageErreur(reponse, "Suppression impossible.") };
  }
  await effacerCookie();
  redirect("/compte");
}
