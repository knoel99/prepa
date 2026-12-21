// Page /statistiques : synthèse des tables d'audience servies par /api/catalog/audience/
// (scripts/audience.py, workflow nocturne audience.yml, docs/AUDIENCE.md). Fonctions pures.

export type JourAudience = {
  jour: string;
  requetes: number;
  visiteurs: number;
  pages_chargees: number;
  visiteurs_plafond: number;
  telechargements: number;
  mcp: number;
  mcp_outils_appeles: number;
  http_5xx: number;
  temps_p95_ms: number | null;
} & Record<string, number | string | null>;

export type TableauAudience = {
  jours: JourAudience[];
  pages: { jour: string; page: string; vues: number }[];
  agents: { jour: string; famille: string; libelle: string; agent: string; requetes: number }[];
  pages_ia: { jour: string; page: string; requetes: number }[];
};

export type Classement = { nom: string; libelle?: string; total: number }[];

/** Familles de robots d'IA (colonnes du jour et `famille` des agents). */
export const FAMILLES_IA = ["ia_utilisateur", "ia_navigateur", "ia_recherche", "ia_entrainement"] as const;

export function requetesIa(jour: JourAudience): number {
  return FAMILLES_IA.reduce((somme, f) => somme + (Number(jour[f]) || 0), 0);
}

function classer<T extends { jour: string }>(
  lignes: T[], depuis: string, cle: (l: T) => string, valeur: (l: T) => number, max: number,
  libelle?: (l: T) => string,
): Classement {
  const totaux = new Map<string, { nom: string; libelle?: string; total: number }>();
  for (const l of lignes) {
    if (l.jour < depuis) continue;
    const nom = cle(l);
    const entree = totaux.get(nom) ?? { nom, libelle: libelle?.(l), total: 0 };
    entree.total += valeur(l);
    totaux.set(nom, entree);
  }
  return [...totaux.values()].sort((a, b) => b.total - a.total || a.nom.localeCompare(b.nom)).slice(0, max);
}

/** Jours affichés (les `nbJours` derniers) et classements sur les `fenetre` derniers jours. */
export function syntheseAudience(t: TableauAudience, nbJours = 30, fenetre = 7) {
  const jours = [...t.jours].sort((a, b) => a.jour.localeCompare(b.jour)).slice(-nbJours);
  const dernier = jours.at(-1) ?? null;
  const depuis = jours.at(-fenetre)?.jour ?? "";
  return {
    jours,
    dernier,
    veille: jours.at(-2) ?? null,
    depuis,
    pages: classer(t.pages, depuis, (l) => l.page, (l) => l.vues, 15),
    agentsIa: classer(
      t.agents.filter((a) => (FAMILLES_IA as readonly string[]).includes(a.famille)),
      depuis, (l) => l.agent, (l) => l.requetes, 15, (l) => l.libelle,
    ),
    pagesIa: classer(t.pages_ia, depuis, (l) => l.page, (l) => l.requetes, 15),
    mcp: classer(
      t.agents.filter((a) => a.famille.startsWith("mcp_")),
      depuis, (l) => `${l.famille}|${l.agent}`, (l) => l.requetes, 15, (l) => l.libelle,
    ),
  };
}

/** Requêtes du jour par grand type de visiteur, dans l'ordre d'empilement. */
export function repartitionRequetes(jour: JourAudience): { libelle: string; valeur: number }[] {
  const nombre = (cle: string) => Number(jour[cle]) || 0;
  const navigateurs = nombre("navigateurs");
  const ia = requetesIa(jour);
  const moteurs = nombre("moteurs");
  return [
    { libelle: "Navigateurs et robots déguisés", valeur: navigateurs },
    { libelle: "Robots d'IA", valeur: ia },
    { libelle: "Moteurs de recherche", valeur: moteurs },
    { libelle: "Autres robots", valeur: Math.max(0, jour.requetes - navigateurs - ia - moteurs) },
  ];
}

/** Haut d'axe « rond » (1, 2 ou 5 × 10ⁿ) au-dessus de `max`, et ses quatre graduations. */
export function graduations(max: number): number[] {
  const pas0 = Math.max(max, 1) / 4;
  const puissance = 10 ** Math.floor(Math.log10(pas0));
  // Au moins 1 : des comptes, jamais de graduation fractionnaire.
  const pas = Math.max(1, [1, 2, 5, 10].map((m) => m * puissance).find((p) => p >= pas0)!);
  return [0, 1, 2, 3, 4].map((i) => i * pas);
}
