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
  /** Visiteurs par opérateur de réseau (absent des jours comptés avant décembre 2026). */
  reseaux?: { jour: string; reseau: string; pays: string; hebergeur?: boolean; visiteurs: number }[];
};

export type Classement = { nom: string; libelle?: string; total: number }[];

/** Familles de robots d'IA (colonnes du jour et `famille` des agents). */
export const FAMILLES_IA = ["ia_utilisateur", "ia_navigateur", "ia_recherche", "ia_entrainement"] as const;

export function requetesIa(jour: JourAudience): number {
  return FAMILLES_IA.reduce((somme, f) => somme + (Number(jour[f]) || 0), 0);
}

function classer<T extends { jour: string }>(
  lignes: T[], depuis: string, jusqua: string, cle: (l: T) => string, valeur: (l: T) => number, max: number,
  libelle?: (l: T) => string,
): Classement {
  const totaux = new Map<string, { nom: string; libelle?: string; total: number }>();
  for (const l of lignes) {
    if (l.jour < depuis || l.jour > jusqua) continue;
    const nom = cle(l);
    const entree = totaux.get(nom) ?? { nom, libelle: libelle?.(l), total: 0 };
    entree.total += valeur(l);
    totaux.set(nom, entree);
  }
  return [...totaux.values()].sort((a, b) => b.total - a.total || a.nom.localeCompare(b.nom)).slice(0, max);
}

/** Jours affichés (les `nbJours` derniers) et classements sur les `fenetre` derniers jours. */
export const PERIODES = { "7": "7 jours", "30": "30 jours", "90": "90 jours", tout: "Tout" } as const;
export type Periode = keyof typeof PERIODES;
export type Affichage = "courbes" | "barres";
/** Une période prédéfinie (comptée depuis le dernier jour connu), ou des dates `du`/`au`. */
export type FiltresAudience = { periode: Periode | null; du: string | null; au: string | null; affichage: Affichage };
export const FILTRES_DEFAUT: FiltresAudience = { periode: "30", du: null, au: null, affichage: "barres" };

type Parametres = Record<string, string | string[] | undefined>;
const premier = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
const jourValide = (v: string | undefined) =>
  v && /^\d{4}-\d{2}-\d{2}$/.test(v) && !Number.isNaN(Date.parse(v)) ? v : null;

/** Filtres lus dans l'adresse ; toute valeur inconnue retombe sur le défaut. */
export function lireFiltres(p: Parametres): FiltresAudience {
  let du = jourValide(premier(p.du));
  let au = jourValide(premier(p.au));
  if (du && au && du > au) [du, au] = [au, du];
  const brut = premier(p.periode) ?? "";
  const periode = du || au ? null : Object.hasOwn(PERIODES, brut) ? (brut as Periode) : FILTRES_DEFAUT.periode;
  return { periode, du, au, affichage: premier(p.affichage) === "courbes" ? "courbes" : "barres" };
}

/** Adresse de la page pour ces filtres, sans les valeurs par défaut. */
export function hrefStatistiques(f: FiltresAudience): string {
  const q = new URLSearchParams();
  if (f.periode && f.periode !== FILTRES_DEFAUT.periode) q.set("periode", f.periode);
  if (!f.periode && f.du) q.set("du", f.du);
  if (!f.periode && f.au) q.set("au", f.au);
  if (f.affichage !== FILTRES_DEFAUT.affichage) q.set("affichage", f.affichage);
  return q.size ? `/statistiques?${q}` : "/statistiques";
}

/** Jours retenus par les filtres ; classements et répartitions portent sur les mêmes jours. */
export function syntheseAudience(t: TableauAudience, f: FiltresAudience = FILTRES_DEFAUT) {
  const tous = [...t.jours].sort((a, b) => a.jour.localeCompare(b.jour));
  const jours = f.periode === "tout" ? tous
    : f.periode ? tous.slice(-Number(f.periode))
    : tous.filter((j) => (!f.du || j.jour >= f.du) && (!f.au || j.jour <= f.au));
  const dernier = jours.at(-1) ?? null;
  const depuis = jours[0]?.jour ?? "";
  const jusqua = dernier?.jour ?? "";
  return {
    jours,
    dernier,
    veille: jours.at(-2) ?? null,
    depuis,
    /** Bornes des données, pour les champs de date. */
    bornes: { min: tous[0]?.jour ?? "", max: tous.at(-1)?.jour ?? "" },
    pages: classer(t.pages, depuis, jusqua, (l) => l.page, (l) => l.vues, 15),
    agentsIa: classer(
      t.agents.filter((a) => (FAMILLES_IA as readonly string[]).includes(a.famille)),
      depuis, jusqua, (l) => l.agent, (l) => l.requetes, 15, (l) => l.libelle,
    ),
    pagesIa: classer(t.pages_ia, depuis, jusqua, (l) => l.page, (l) => l.requetes, 15),
    mcp: classer(
      t.agents.filter((a) => a.famille.startsWith("mcp_")),
      depuis, jusqua, (l) => `${l.famille}|${l.agent}`, (l) => l.requetes, 15, (l) => l.libelle,
    ),
    /** Réseaux des visiteurs, puis ceux des hébergeurs (robots retirés des visiteurs). */
    reseaux: classer((t.reseaux ?? []).filter((l) => !l.hebergeur), depuis, jusqua,
      (l) => l.reseau, (l) => l.visiteurs, 15, (l) => l.pays),
    hebergeurs: classer((t.reseaux ?? []).filter((l) => l.hebergeur), depuis, jusqua,
      (l) => l.reseau, (l) => l.visiteurs, 15, (l) => l.pays),
    pics: pics(tous, t.reseaux ?? []).filter((p) => p.jour >= depuis && p.jour <= jusqua),
  };
}

export type Pic = {
  jour: string; visiteurs: number; mediane: number;
  /** Les trois premiers réseaux du jour, s'ils pèsent au moins 10 %, et leur part des visiteurs (0 à 1). */
  reseaux: { reseau: string; pays: string; part: number }[];
  /** Part des visiteurs qui n'ont lu qu'une page (null si non comptée ce jour-là). */
  unePage: number | null;
};

const mediane = (v: number[]) => {
  const t = [...v].sort((a, b) => a - b);
  return t.length === 0 ? 0 : t.length % 2 ? t[(t.length - 1) / 2] : (t[t.length / 2 - 1] + t[t.length / 2]) / 2;
};

/**
 * Jours où les visiteurs dépassent trois fois la médiane des sept jours précédents
 * (et au moins 50), avec ce qui l'explique : réseaux d'origine et visites d'une page.
 */
export function pics(jours: JourAudience[], reseaux: NonNullable<TableauAudience["reseaux"]>): Pic[] {
  return jours.flatMap((j, i) => {
    const m = mediane(jours.slice(Math.max(0, i - 7), i).map((x) => x.visiteurs));
    if (i < 3 || j.visiteurs < 50 || j.visiteurs < 3 * m) return [];
    // Les hébergeurs sont déjà hors des visiteurs : seuls comptent les autres réseaux.
    const parts = reseaux.filter((r) => r.jour === j.jour && !r.hebergeur).sort((a, b) => b.visiteurs - a.visiteurs).slice(0, 3)
      .map((r) => ({ reseau: r.reseau, pays: r.pays, part: r.visiteurs / j.visiteurs }))
      .filter((r) => r.part >= 0.1);
    const une = j.visiteurs_une_page;
    return [{ jour: j.jour, visiteurs: j.visiteurs, mediane: m, reseaux: parts, unePage: typeof une === "number" ? une / j.visiteurs : null }];
  });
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
