/** Origine Django (réseau privé en prod, loopback en dev). Jamais exposée au navigateur. */

export function origineApi(): string {
  const brut = (process.env.API_ORIGIN ?? "http://127.0.0.1:8000").trim().replace(/\/$/, "");
  if (brut.startsWith("http://") || brut.startsWith("https://")) return brut;
  // `fromService.hostport` Render vaut `hote:port`, sans schéma.
  return `http://${brut}`;
}

export function entetesInternes(init?: HeadersInit): Headers {
  const entetes = new Headers(init);
  if (!entetes.has("Accept")) entetes.set("Accept", "application/json");
  return entetes;
}
