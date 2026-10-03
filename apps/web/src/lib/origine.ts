import { headers } from "next/headers";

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

export function entetesInternes(init?: HeadersInit): Headers {
  const entetes = new Headers(init);
  if (!entetes.has("Accept")) entetes.set("Accept", "application/json");
  return entetes;
}
