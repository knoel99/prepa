"use server";

import { redirect } from "next/navigation";

import { entetesInternes, origineApi } from "@/lib/origine";
import { jetonAcces } from "@/lib/session";

const CHECKOUT = /^https:\/\/checkout\.stripe\.com\//i;
const PORTAIL = /^https:\/\/billing\.stripe\.com\//i;

function forfaitPayant(valeur: string): valeur is "pro" | "max5" | "max20" {
  return valeur === "pro" || valeur === "max5" || valeur === "max20";
}

function urlAutorisee(brut: unknown, motif: RegExp): string | null {
  return typeof brut === "string" && motif.test(brut) ? brut : null;
}

export async function souscrire(formData: FormData): Promise<void> {
  const forfait = String(formData.get("forfait") ?? "");
  if (!forfaitPayant(forfait)) redirect("/tarifs?paiement=indisponible");
  const access = await jetonAcces();
  if (!access) redirect("/compte/connexion?ensuite=/tarifs");
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/auth/abonnement/checkout/`, {
      method: "POST",
      headers: entetesInternes({
        Authorization: `Bearer ${access}`,
        "Content-Type": "application/json",
      }),
      body: JSON.stringify({ forfait }),
      cache: "no-store",
    });
  } catch {
    redirect("/tarifs?paiement=indisponible");
  }
  if (reponse.status === 401) redirect("/compte/connexion?ensuite=/tarifs");
  if (reponse.status === 409) redirect("/compte");
  if (!reponse.ok) redirect("/tarifs?paiement=indisponible");
  const corps = (await reponse.json().catch(() => null)) as { url?: unknown } | null;
  const url = urlAutorisee(corps?.url, CHECKOUT);
  if (!url) redirect("/tarifs?paiement=indisponible");
  redirect(url);
}

export async function ouvrirPortail(): Promise<void> {
  const access = await jetonAcces();
  if (!access) redirect("/compte/connexion?ensuite=/compte");
  let reponse: Response;
  try {
    reponse = await fetch(`${origineApi()}/api/auth/abonnement/portail/`, {
      method: "POST",
      headers: entetesInternes({
        Authorization: `Bearer ${access}`,
        "Content-Type": "application/json",
      }),
      body: "{}",
      cache: "no-store",
    });
  } catch {
    redirect("/compte?paiement=indisponible");
  }
  if (reponse.status === 401) redirect("/compte/connexion?ensuite=/compte");
  if (!reponse.ok) redirect("/compte?paiement=indisponible");
  const corps = (await reponse.json().catch(() => null)) as { url?: unknown } | null;
  const url = urlAutorisee(corps?.url, PORTAIL);
  if (!url) redirect("/compte?paiement=indisponible");
  redirect(url);
}
