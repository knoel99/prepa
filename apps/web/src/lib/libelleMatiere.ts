const SIGLES = new Set([
  "mp",
  "mpi",
  "pc",
  "psi",
  "pt",
  "tsi",
  "tpc",
  "bcpst",
  "tb",
  "ecg",
  "ect",
  "lv1",
  "lv2",
]);

/**
 * Libellé lisible d'une matière que l'API renvoie en slug (« chimie-a »,
 * « maths-pc ») : espaces, capitale initiale, lettre d'épreuve et sigle
 * de filière en capitales. Un nom déjà rédigé passe tel quel.
 */
export function libelleMatiere(matiere: string): string {
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(matiere)) return matiere;
  return matiere
    .split("-")
    .map((mot, i) => {
      if (mot.length === 1 || SIGLES.has(mot)) return mot.toUpperCase();
      return i === 0 ? mot[0].toUpperCase() + mot.slice(1) : mot;
    })
    .join(" ");
}
