/**
 * Graphie affichée des filières.
 * Le slug d'une épreuve déjà simple ne change pas. mp et MP s'affichent MP.
 * Une liste (mp-mpi, mp-mpi-pc-psi-tpc-tsi) n'est pas une filière du menu :
 * chaque sigle connu s'affiche seul. Le titre peut encore joindre les sigles.
 * X-ENS n'est pas une filière. C'est un concours, voir libelleBanque.
 */

const SEGMENTS: Readonly<Record<string, string>> = {
  mp: "MP",
  pc: "PC",
  psi: "PSI",
  mpi: "MPI",
  pt: "PT",
  tsi: "TSI",
  tpc: "TPC",
  tb: "TB",
  ats: "ATS",
  bcpst: "BCPST",
  ecg: "ECG",
  ect: "ECT",
  maths: "Maths",
  physique: "Physique",
  chimie: "Chimie",
  lycee: "Lycée",
  externe: "Externe",
  "1a": "1A",
  bl: "BL",
  al: "AL",
  auditeurs: "Auditeurs",
};

// Du plus long au plus court : « mpi » se lit avant « mp ».
// Même liste que `catalog.filieres._CONNUES` : les disciplines et voies
// (Maths, Externe, 1A…) ne constituent pas des listes de filières CPGE.
const SIGLES = ["bcpst", "mpi", "psi", "tpc", "tsi", "ats", "ecg", "ect", "mp", "pc", "pt", "tb"];

/** Sigles séparés par des tirets, chacun dans sa graphie canonique. */
export function libelleFiliere(filiere: string): string {
  const morceaux = filiere
    .trim()
    .split("-")
    .filter((morceau) => morceau.length > 0);
  if (morceaux.length === 0) return filiere.trim();
  return morceaux
    .map((morceau) => {
      const cle = morceau.toLocaleLowerCase("fr");
      return SEGMENTS[cle] ?? morceau.toLocaleUpperCase("fr");
    })
    .join("-");
}

/**
 * Libellés simples si ``filiere`` n'est qu'une liste de sigles connus.
 * ``mp`` et un morceau inconnu (``mp-info``) donnent ``null``.
 */
export function partiesSimples(filiere: string): string[] | null {
  let reste = filiere.trim().toLocaleLowerCase("fr");
  if (!reste) return null;
  const trouvees: string[] = [];
  while (reste.length > 0) {
    if (reste.startsWith("-")) return null;
    const match = SIGLES.find((sigle) => reste === sigle || reste.startsWith(`${sigle}-`));
    if (!match) return null;
    const libelle = SEGMENTS[match];
    if (!libelle || trouvees.includes(libelle)) return null;
    trouvees.push(libelle);
    reste = reste.slice(match.length);
    if (reste.startsWith("-")) {
      reste = reste.slice(1);
      if (!reste) return null;
    }
  }
  if (trouvees.length < 2) return null;
  return trouvees;
}

/**
 * Première filière simple d'une liste, sinon le segment en minuscules.
 * ``mp`` reste ``mp``. ``mp-pc-psi`` donne ``mp``. Un morceau inconnu
 * (``mp-info``) n'est pas une liste : le segment est renvoyé tel quel.
 */
export function filiereCanonique(segment: string): string {
  const brut = segment.trim().toLocaleLowerCase("fr");
  if (!brut) return "";
  let reste = brut;
  const trouvees: string[] = [];
  while (reste.length > 0) {
    if (reste.startsWith("-")) return brut;
    const match = SIGLES.find((sigle) => reste === sigle || reste.startsWith(`${sigle}-`));
    if (!match) return brut;
    trouvees.push(match);
    reste = reste.slice(match.length);
    if (reste.startsWith("-")) {
      reste = reste.slice(1);
      if (!reste) return brut;
    }
  }
  if (trouvees.length < 2) return brut;
  return trouvees[0] ?? brut;
}

/** Une graphie par filière simple, en ordre alphabétique français. */
export function filieresAffichees(filieres: readonly string[]): string[] {
  const vues = new Set<string>();
  for (const nom of filieres) {
    const parties = partiesSimples(nom);
    if (parties) {
      for (const libelle of parties) vues.add(libelle);
    } else {
      vues.add(libelleFiliere(nom));
    }
  }
  return [...vues].sort((a, b) => a.localeCompare(b, "fr"));
}
