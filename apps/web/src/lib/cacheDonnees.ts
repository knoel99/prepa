/**
 * Durée du cache des données, en secondes : 300 (5 min) par défaut, plafond des pages
 * en ISR (`revalidate = 300`). `BELLECOPIE_CACHE_DONNEES_S` peut seulement la raccourcir
 * (instance de vérification : 60 s, pour voir une donnée semée sans attendre 10 min).
 */
export function dureeCacheDonnees(valeur: string | undefined): number {
  const n = Number(valeur);
  return Number.isInteger(n) && n > 0 && n < 300 ? n : 300;
}
