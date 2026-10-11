/**
 * Libellés d'écran des banques.
 * La valeur stockée, la clé et le slug d'URL ne changent pas.
 *
 * L'ordre des groupes est fixe : X-ENS, Mines-Ponts, Centrale-Supélec,
 * puis les autres libellés en ordre alphabétique français. Démo en dernier.
 * Ce n'est pas un classement.
 */

const LIBELLES: Readonly<Record<string, string>> = {
  x: "X-ENS",
  "x-ens": "X-ENS",
  "mines-ponts": "Mines-Ponts",
  "centrale-supelec": "Centrale-Supélec",
  "centrale-supélec": "Centrale-Supélec",
  "agro-veto": "Agro-Véto",
  ats: "ATS",
  "banque-pt": "Banque PT",
  ccinp: "CCINP",
  "e3a-polytech": "e3a-Polytech",
  ens: "ENS",
  g2e: "G2E",
  hec: "HEC",
  // Le slug perd l'accent : `demo_mp_…` s'affiche « Démo », comme la valeur stockée.
  demo: "Démo",
};

/** Têtes de liste, dans l'ordre d'affichage. */
const TETES = ["X-ENS", "Mines-Ponts", "Centrale-Supélec"] as const;

function cleBanque(concours: string): string {
  return concours.trim().toLocaleLowerCase("fr");
}

/** Casse affichée. X et X-ENS, quelle que soit la casse du segment, donnent « X-ENS ». */
export function libelleBanque(concours: string): string {
  return LIBELLES[cleBanque(concours)] ?? concours;
}

/** Comparaison des libellés déjà normalisés. */
export function comparerBanques(a: string, b: string): number {
  const demo = Number(a === "Démo") - Number(b === "Démo");
  if (demo !== 0) return demo;
  const ia = TETES.indexOf(a as (typeof TETES)[number]);
  const ib = TETES.indexOf(b as (typeof TETES)[number]);
  const ra = ia === -1 ? TETES.length : ia;
  const rb = ib === -1 ? TETES.length : ib;
  if (ra !== rb) return ra - rb;
  return a.localeCompare(b, "fr");
}

/** Un libellé par banque, dans l'ordre d'affichage. */
export function banquesAffichees(concours: readonly string[]): string[] {
  return [...new Set(concours.map((nom) => libelleBanque(nom)))].sort(comparerBanques);
}
