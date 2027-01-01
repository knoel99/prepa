import { poserSecretFront } from "./secretFront.ts";

const ORIGINE_API_LOCALE = "http://127.0.0.1:8000";

/**
 * Origine de Django vue du serveur Next : `API_ORIGIN` (URL complète, ou host:port
 * du réseau privé Render, préfixé de `http://`), sinon le loopback de `make dev`.
 */
export function origineApi(): string {
  const brut = (process.env.API_ORIGIN ?? "").trim().replace(/\/$/, "");
  if (!brut) return ORIGINE_API_LOCALE;
  if (brut.startsWith("http://") || brut.startsWith("https://")) return brut;
  return `http://${brut}`;
}

// Relayés tels quels, Django prendrait l'appel pour une URL publique et remplacerait
// l'hôte interne, absent de ALLOWED_HOSTS. Le proxy Render les reposerait de toute
// façon sur un hairpin public ; le secret front couvre ce cas.
export const ENTETES_TRANSMIS = ["x-forwarded-for", "x-forwarded-host", "x-forwarded-proto", "forwarded"] as const;

/** En-têtes serveur Next → Django : secret front posé, en-têtes de relais du navigateur retirés. */
export function entetesInternes(init?: HeadersInit): Headers {
  const entetes = new Headers(init);
  for (const nom of ENTETES_TRANSMIS) entetes.delete(nom);
  poserSecretFront(entetes);
  return entetes;
}
