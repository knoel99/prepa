/**
 * Graphie affichée des filières.
 * La valeur stockée, le slug et la clé R2 ne changent pas.
 * mp et MP s'affichent MP. Une liste composée reste une seule filière,
 * distincte de chacun de ses sigles : mp-mpi s'affiche MP-MPI.
 * X-ENS n'est pas une filière. C'est un concours, voir libelleBanque.
 */

const SEGMENTS: Readonly<Record<string, string>> = {
  mp: "MP",
  mpi: "MPI",
  pc: "PC",
  psi: "PSI",
  pt: "PT",
  tsi: "TSI",
  tpc: "TPC",
  tb: "TB",
  ats: "ATS",
  bcpst: "BCPST",
  ecg: "ECG",
};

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

/** Une graphie par filière, en ordre alphabétique français. */
export function filieresAffichees(filieres: readonly string[]): string[] {
  return [...new Set(filieres.map((nom) => libelleFiliere(nom)))].sort((a, b) =>
    a.localeCompare(b, "fr"),
  );
}
