import { headers } from "next/headers";

import { poserSecretFront } from "./secretFront";

/**
 * Délai maximal des drapeaux publics (paiement, IA) : une API qui accepte la
 * connexion sans répondre ne bloque pas la page. Au-delà, le drapeau vaut false.
 */
export const DELAI_DRAPEAU_MS = 3_000;

/** Origine Django (réseau privé en prod, loopback en dev). Jamais exposée au navigateur. */

export function origineApi(): string {
  const brut = (process.env.API_ORIGIN ?? "http://127.0.0.1:8000").trim().replace(/\/$/, "");
  if (brut.startsWith("http://") || brut.startsWith("https://")) return brut;
  // `fromService.hostport` Render vaut `hote:port`, sans schéma.
  return `http://${brut}`;
}

/** Origine vue par le navigateur, pour les redirect_uri des fournisseurs. */
export async function origineNavigateur(): Promise<string> {
  const entetes = await headers();
  const hote = (entetes.get("x-forwarded-host") ?? entetes.get("host") ?? "").split(",")[0].trim();
  const proto = (entetes.get("x-forwarded-proto") ?? "http").split(",")[0].trim();
  if (!hote || /[\s/\\]/.test(hote) || (proto !== "http" && proto !== "https")) {
    throw new Error("Origine du navigateur illisible.");
  }
  return `${proto}://${hote}`;
}

/** En-têtes BFF → Django : secret front, sans relayer les X-Forwarded-* du navigateur. */
export function entetesInternes(init?: HeadersInit): Headers {
  const entetes = new Headers(init);
  if (!entetes.has("Accept")) entetes.set("Accept", "application/json");
  // Si Node/undici relayaient ces en-têtes, VueInterne prendrait la requête
  // pour une URL publique. Le proxy Render les reposerait de toute façon
  // sur un hairpin public ; le secret front couvre ce cas.
  entetes.delete("x-forwarded-for");
  entetes.delete("x-forwarded-host");
  entetes.delete("x-forwarded-proto");
  entetes.delete("forwarded");
  poserSecretFront(entetes);
  return entetes;
}
