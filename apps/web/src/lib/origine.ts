import { poserSecretFront } from "./secretFront";

export { origineApi } from "./origineApi";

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
