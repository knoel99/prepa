export const ORIGINE_API_LOCALE = "http://127.0.0.1:8000";

function httpDepuisHostport(hotePort: string): string {
  return `http://${hotePort}`;
}

export function origineApi(): string {
  const brut = (process.env.API_ORIGIN ?? "").trim().replace(/\/$/, "");
  if (!brut) return ORIGINE_API_LOCALE;
  if (brut.startsWith("http://") || brut.startsWith("https://")) return brut;
  return httpDepuisHostport(brut);
}

export function cibleApi(chemin: string): URL {
  return new URL(chemin, origineApi());
}
