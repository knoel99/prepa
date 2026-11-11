/**
 * Pages retirées (site gratuit, sans IA intégrée), encore indexées : redirections
 * permanentes (308) vers la page qui les remplace. Lues par `next.config.ts`.
 */
export const REDIRECTIONS_RETRAITS = [
  { source: "/tarifs", destination: "/soutenir" },
  { source: "/abonnement/:chemin*", destination: "/soutenir" },
  { source: "/entrainement", destination: "/epreuves" },
  { source: "/entrainement/:chemin*", destination: "/epreuves" },
  { source: "/cgv", destination: "/mentions-legales" },
  { source: "/compte/depots/:chemin*", destination: "/compte" },
] as const;

export function redirectionsRetraits() {
  return REDIRECTIONS_RETRAITS.map((r) => ({ ...r, permanent: true as const }));
}
