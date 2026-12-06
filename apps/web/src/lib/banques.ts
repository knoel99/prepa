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

// Appelées pour chacune des ~4 000 fiches à chaque page (filtres, tri, similaires, pied de
// page) : `toLocaleLowerCase` et `localeCompare` refaisaient à chaque appel un travail ICU qui
// pesait le quart du temps processeur du front (profil du banc 0,5 CPU, 25 novembre 2026).
// Les valeurs de `concours` sont en nombre fini : on garde chaque résultat.
const libellesVus = new Map<string, string>();
const famillesVues = new Map<string, Famille | undefined>();
const collateurFr = new Intl.Collator("fr").compare;

/** Casse affichée. X et X-ENS, quelle que soit la casse du segment, donnent « X-ENS ». */
export function libelleBanque(concours: string): string {
  const vu = libellesVus.get(concours);
  if (vu !== undefined) return vu;
  // `hasOwn` : « __proto__ » ou « constructor » ne sont pas des banques.
  const cle = cleBanque(concours);
  const libelle = Object.hasOwn(LIBELLES, cle) ? (LIBELLES[cle] ?? concours) : concours;
  if (libellesVus.size < 10_000) libellesVus.set(concours, libelle);
  return libelle;
}

/** Pour les écrits antérieurs à la banque commune de 2011, la fiche nomme le concours propre à l’X. */
export function libelleConcoursSession(concours: string, annee: number): string {
  if (annee < 2011 && cleBanque(concours) === "x") return "École polytechnique";
  return libelleBanque(concours);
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
  return collateurFr(a, b);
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
  { id: "examens-scolaires", libelle: "Bac et examens scolaires" },
  { id: "certifications", libelle: "Certifications" },
  { id: "diplomes-professionnels", libelle: "Diplômes professionnels" },
  { id: "arts-culture", libelle: "Arts et culture" },
  { id: "competitions-scolaires", libelle: "Compétitions scolaires" },
] as const;

export type Famille = (typeof FAMILLES)[number]["id"];

/**
 * Seul endroit qui range une banque dans une famille, par libellé d'écran
 * (toutes les graphies stockées d'une banque y mènent). Les ENS vont avec les
 * ingénieurs : leurs épreuves sont celles des CPGE scientifiques, passées par
 * les mêmes candidats que X-ENS. La Démo est un sujet MP.
 * HEC est l'ancien nom de la banque BCE.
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
  BIMer: "examens-scolaires",
  "CFG": "examens-scolaires",
  "Bac général": "examens-scolaires",
  "Bac technologique": "examens-scolaires",
  "Bac professionnel": "examens-scolaires",
  "CAP": "examens-scolaires",
  "BP": "examens-scolaires",
  "BMA": "examens-scolaires",
  "CS": "examens-scolaires",
  "BTS": "diplomes-professionnels",
  BT: "diplomes-professionnels",
  "BTSA": "diplomes-professionnels",
  "BTS maritime": "diplomes-professionnels",
  "CAPa": "diplomes-professionnels",
  "TCF": "certifications",
  "DELF": "certifications",
  "DALF": "certifications",
  "ENS Louis-Lumière": "arts-culture",
  "La Fémis": "arts-culture",
  "ENSATT": "arts-culture",
  "CNSMD de Paris": "arts-culture",
  "CNSMD de Lyon": "arts-culture",
  "Castor informatique": "competitions-scolaires",
  "Concours général des métiers": "competitions-scolaires",
  "Olympiades nationales de mathématiques": "competitions-scolaires",
  "Olympiades internationales de mathématiques": "competitions-scolaires",
  "Olympiades internationales de chimie": "competitions-scolaires",
  "Olympiades nationales de la chimie": "competitions-scolaires",
  "Olympiades nationales de géosciences": "competitions-scolaires",
  "CAPET": "enseignement",
  "CAPLP": "enseignement",
  "CAPEPS": "enseignement",
  "CPE": "enseignement",
  "PsyEN": "enseignement",
  "Douanes": "fonction-publique",
  "Greffier": "fonction-publique",
  "DSGJ": "fonction-publique",
  "CPIP": "fonction-publique",
  "DGFiP": "fonction-publique",
  "Gendarmerie": "fonction-publique",
  "Attaché principal territorial": "fonction-publique",
  "Rédacteur territorial": "fonction-publique",
  "INP": "fonction-publique",
  "CNG": "fonction-publique",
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
  if (famillesVues.has(concours)) return famillesVues.get(concours);
  const libelle = libelleBanque(concours);
  const famille = Object.hasOwn(FAMILLE_DE_BANQUE, libelle) ? FAMILLE_DE_BANQUE[libelle] : undefined;
  if (famillesVues.size < 10_000) famillesVues.set(concours, famille);
  return famille;
}

/** Libellés des banques d'une famille, dans l'ordre d'affichage. */
export function banquesDeFamille(famille: Famille): string[] {
  return Object.keys(FAMILLE_DE_BANQUE)
    .filter((libelle) => FAMILLE_DE_BANQUE[libelle] === famille)
    .sort(comparerBanques);
}
