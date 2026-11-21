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
  bce: "BCE",
  ecricome: "ECRICOME",
  agregation: "Agrégation",
  agrégation: "Agrégation",
  capes: "CAPES",
  crpe: "CRPE",
  insp: "INSP",
  iep: "IEP",
  bel: "BEL",
  enm: "ENM",
  "geipi-polytech": "Geipi Polytech",
  "geipi polytech": "Geipi Polytech",
  "concours-general": "Concours général",
  "concours général": "Concours général",
  // Le slug perd l'accent : `demo_mp_…` s'affiche « Démo », comme la valeur stockée.
  demo: "Démo",
  dnb: "DNB",
  bia: "BIA",
};

/** Têtes de liste, dans l'ordre d'affichage. */
const TETES = ["X-ENS", "Mines-Ponts", "Centrale-Supélec"] as const;

function cleBanque(concours: string): string {
  return concours.trim().toLocaleLowerCase("fr");
}

/** Casse affichée. X et X-ENS, quelle que soit la casse du segment, donnent « X-ENS ». */
export function libelleBanque(concours: string): string {
  // `hasOwn` : « __proto__ » ou « constructor » ne sont pas des banques.
  const cle = cleBanque(concours);
  return Object.hasOwn(LIBELLES, cle) ? (LIBELLES[cle] ?? concours) : concours;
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

// ------------------------------------------------------------------ Familles

/**
 * Familles de concours : premier niveau du filtre du catalogue, avant la banque
 * (`docs/PLAN-BANQUES.md` § 4). L'identifiant est le paramètre d'adresse
 * `famille` ; l'ordre est celui de l'affichage.
 */
export const FAMILLES = [
  { id: "ingenieurs", libelle: "Ingénieurs" },
  { id: "commerce", libelle: "Commerce" },
  { id: "enseignement", libelle: "Enseignement" },
  { id: "fonction-publique", libelle: "Fonction publique" },
  { id: "lettres", libelle: "Lettres et sciences sociales" },
  { id: "post-bac", libelle: "Post-bac et lycée" },
  { id: "examens-scolaires", libelle: "Examens scolaires" },
] as const;

export type Famille = (typeof FAMILLES)[number]["id"];

/**
 * Seul endroit qui range une banque dans une famille, par libellé d'écran
 * (toutes les graphies stockées d'une banque y mènent). Les ENS vont avec les
 * ingénieurs : leurs épreuves sont celles des CPGE scientifiques, passées par
 * les mêmes candidats que X-ENS ; « Enseignement » est réservé à l'agrégation
 * et au CAPES. La Démo est un sujet MP. HEC est l'ancien nom de la banque BCE.
 * Une banque absente d'ici n'apparaît que sous « Tous les concours ».
 */
const FAMILLE_DE_BANQUE: Readonly<Record<string, Famille>> = {
  "X-ENS": "ingenieurs",
  ENS: "ingenieurs",
  "Mines-Ponts": "ingenieurs",
  "Centrale-Supélec": "ingenieurs",
  CCINP: "ingenieurs",
  "e3a-Polytech": "ingenieurs",
  "Banque PT": "ingenieurs",
  ATS: "ingenieurs",
  G2E: "ingenieurs",
  "Agro-Véto": "ingenieurs",
  Démo: "ingenieurs",
  BCE: "commerce",
  HEC: "commerce",
  ECRICOME: "commerce",
  Agrégation: "enseignement",
  CAPES: "enseignement",
  CRPE: "enseignement",
  INSP: "fonction-publique",
  IEP: "fonction-publique",
  ENM: "fonction-publique",
  BEL: "lettres",
  "Geipi Polytech": "post-bac",
  "Concours général": "post-bac",
  DNB: "examens-scolaires",
  BIA: "examens-scolaires",
};

/** Lit le paramètre d'adresse ; une valeur inconnue vaut « tous les concours ». */
export function lireFamille(valeur: string | undefined): Famille | undefined {
  const cle = (valeur ?? "").trim().toLocaleLowerCase("fr");
  return FAMILLES.find((famille) => famille.id === cle)?.id;
}

export function libelleFamille(famille: Famille): string {
  return FAMILLES.find((item) => item.id === famille)?.libelle ?? famille;
}

/** Famille d'une banque stockée, quelle que soit sa graphie. */
export function familleBanque(concours: string): Famille | undefined {
  const libelle = libelleBanque(concours);
  return Object.hasOwn(FAMILLE_DE_BANQUE, libelle) ? FAMILLE_DE_BANQUE[libelle] : undefined;
}

/** Libellés des banques d'une famille, dans l'ordre d'affichage. */
export function banquesDeFamille(famille: Famille): string[] {
  return Object.keys(FAMILLE_DE_BANQUE)
    .filter((libelle) => FAMILLE_DE_BANQUE[libelle] === famille)
    .sort(comparerBanques);
}

/**
 * Familles qui ont au moins une banque publiée, dans l'ordre d'affichage.
 * Une famille sans épreuve n'est pas proposée : elle ouvrirait une liste vide.
 */
export function famillesPresentes(concours: readonly string[]): Famille[] {
  const vues = new Set(concours.map(familleBanque));
  return FAMILLES.map((famille) => famille.id).filter((id) => vues.has(id));
}
