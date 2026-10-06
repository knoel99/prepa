import { redirect } from "next/navigation";

import type { DepotDetail, DepotResume } from "@/lib/depots";
import { retourDepotSur } from "@/lib/depots";
import { entetesInternes, origineApi } from "@/lib/origine";
import { jetonAccesSansRafraichir, lireSessionPublique } from "@/lib/session";

type PageDepots<T> = { count: number; next: string | null; results: T[] };

export async function exigerJeton(retour: string): Promise<string> {
  const session = await lireSessionPublique();
  if (!session) redirect("/compte/connexion");
  const access = await jetonAccesSansRafraichir();
  if (!access) {
    redirect(`/compte/depots/rafraichir?puis=${encodeURIComponent(retourDepotSur(retour))}`);
  }
  return access;
}

async function lire<T>(access: string, chemin: string): Promise<T> {
  const reponse = await fetch(`${origineApi()}/api/catalog/depots/${chemin}`, {
    headers: entetesInternes({ Authorization: `Bearer ${access}` }),
    cache: "no-store",
  });
  if (reponse.status === 401) redirect("/compte/connexion");
  if (!reponse.ok) {
    throw new Error(String(reponse.status));
  }
  return reponse.json() as Promise<T>;
}

export async function listerDepots(access: string): Promise<DepotResume[]> {
  const depots: DepotResume[] = [];
  for (let page = 1; page <= 5; page += 1) {
    const data = await lire<PageDepots<DepotResume>>(access, page > 1 ? `?page=${page}` : "");
    depots.push(...data.results);
    if (!data.next || data.results.length === 0) break;
  }
  return depots;
}

export async function lireDepot(access: string, id: number): Promise<DepotDetail | null> {
  const reponse = await fetch(`${origineApi()}/api/catalog/depots/${id}/`, {
    headers: entetesInternes({ Authorization: `Bearer ${access}` }),
    cache: "no-store",
  });
  if (reponse.status === 401) redirect("/compte/connexion");
  if (reponse.status === 404) return null;
  if (!reponse.ok) throw new Error(String(reponse.status));
  return reponse.json() as Promise<DepotDetail>;
}
