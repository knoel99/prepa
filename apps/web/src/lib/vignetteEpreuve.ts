import { libelleBanque } from "./banques.ts";
import { libelleFiliere } from "./filieres.ts";
import { libelleMatiere } from "./libelleMatiere.ts";

const ANNEE = /^\d{4}$/;

/** Champs affichés sur la vignette. Déjà passés par les libellés du site. */
export type VignetteEpreuve = {
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
};

/**
 * Identité d'une fiche lue dans son slug, même ancre d'année que `decouper_slug`.
 * Pas d'appel au détail : ce point de terminaison charge le corps des copies.
 */
export function vignetteDepuisSlug(slug: string): VignetteEpreuve | null {
  const morceaux = slug.split("_").filter((morceau) => morceau.length > 0);
  const index = morceaux.findIndex((morceau, i) => i >= 3 && ANNEE.test(morceau));
  if (index < 3) return null;
  if (morceaux.slice(index + 1).some((morceau) => morceau.length > 0)) return null;
  const concours = morceaux.slice(0, index - 2).join("_");
  const filiere = morceaux[index - 2];
  const matiere = morceaux[index - 1];
  if (!concours || !filiere || !matiere) return null;
  return {
    concours: libelleBanque(concours),
    filiere: libelleFiliere(filiere),
    matiere: libelleMatiere(matiere),
    annee: Number(morceaux[index]),
  };
}
