// Frais du site affichés sur /soutenir, relevés sur les factures du propriétaire.
// Hors génération des corrigés par les modèles d'IA, payée à part et non comptée ici.

export type Frais = { date: string; fournisseur: string; poste: string; montant: number; devise: "EUR" | "USD" };

/** Cours de référence BCE servant à convertir les dollars. */
export const TAUX_USD = { dollarsPourUnEuro: 1.0704, date: "2026-12-18" };

/** Date du dernier relevé des factures. */
export const FRAIS_A_JOUR = "2026-12-21";

export const FRAIS: Frais[] = [
  { date: "2026-10-02", fournisseur: "Gandi", poste: "Nom de domaine labellecopie.fr (1 an)", montant: 7.2, devise: "EUR" },
  { date: "2026-11-09", fournisseur: "Gandi", poste: "Nom de domaine sujet-corriges.ai (2 ans)", montant: 233.86, devise: "EUR" },
  { date: "2026-11-02", fournisseur: "Render", poste: "Base PostgreSQL", montant: 5.91, devise: "USD" },
  { date: "2026-11-02", fournisseur: "Render", poste: "Serveurs du site et de l'API", montant: 12.96, devise: "USD" },
  { date: "2026-12-01", fournisseur: "Render", poste: "Abonnement de l'espace", montant: 4.73, devise: "USD" },
  { date: "2026-12-01", fournisseur: "Render", poste: "Base PostgreSQL", montant: 6.3, devise: "USD" },
  { date: "2026-12-01", fournisseur: "Render", poste: "Serveurs du site et de l'API", montant: 14.0, devise: "USD" },
  { date: "2026-11-23", fournisseur: "GitHub", poste: "Actions (publication, statistiques)", montant: 2.73, devise: "USD" },
  { date: "2026-11-02", fournisseur: "Cloudflare", poste: "Stockage des PDF (R2)", montant: 0, devise: "USD" },
  { date: "2026-12-02", fournisseur: "Cloudflare", poste: "Stockage des PDF (R2)", montant: 0, devise: "USD" },
];

// shortcut: total des dons recopié à la main depuis Stripe ; le lire par l'API Stripe si les dons deviennent fréquents.
export const DONS_RECUS = 0;

const centimes = (euros: number) => Math.round(euros * 100) / 100;
export const enEuros = (f: Frais) => (f.devise === "EUR" ? f.montant : f.montant / TAUX_USD.dollarsPourUnEuro);

/** Total en euros, détail par fournisseur (ordre décroissant) et part couverte par les dons (0 à 1). */
export function couvertureFrais(frais: Frais[] = FRAIS, dons: number = DONS_RECUS) {
  const parFournisseur = new Map<string, { fournisseur: string; euros: number; dollars: number }>();
  for (const f of frais) {
    const ligne = parFournisseur.get(f.fournisseur) ?? { fournisseur: f.fournisseur, euros: 0, dollars: 0 };
    ligne.euros += enEuros(f);
    if (f.devise === "USD") ligne.dollars += f.montant;
    parFournisseur.set(f.fournisseur, ligne);
  }
  const lignes = [...parFournisseur.values()]
    .map((l) => ({ ...l, euros: centimes(l.euros), dollars: centimes(l.dollars) }))
    .sort((a, b) => b.euros - a.euros || a.fournisseur.localeCompare(b.fournisseur));
  const total = centimes(frais.reduce((s, f) => s + enEuros(f), 0));
  return { lignes, total, dons, part: total > 0 ? Math.min(1, dons / total) : 0 };
}
