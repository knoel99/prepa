/**
 * Tuiles de concours de l'accueil (règles pures).
 *
 * Source : `GET /api/catalog/accueil/` (épreuves et épreuves corrigées par
 * banque). Une tuile par libellé de banque, regroupées par famille
 * (`lib/banques.ts`), classées par nombre d'épreuves, puis d'épreuves corrigées,
 * puis dans l'ordre d'affichage des banques. Le classement est donc toujours
 * déterministe.
 */

import {
  FAMILLES,
  comparerBanques,
  familleBanque,
  libelleBanque,
  libelleFamille,
  type Famille,
} from "./banques.ts";
import { hrefFiltres, toutSupprimer } from "./filtres.ts";

export type LigneConcours = {
  concours: string;
  nb_epreuves: number;
  nb_corrigees: number;
};

export type Tuile = {
  libelle: string;
  /** Valeur stockée envoyée dans `concours=` (la première vue). */
  concours: string;
  famille?: Famille;
  nbEpreuves: number;
  nbCorrigees: number;
  href: string;
};

export type GroupeTuiles = { id: Famille | "autres"; libelle: string; tuiles: Tuile[] };

function entier(valeur: unknown): number {
  return typeof valeur === "number" && Number.isInteger(valeur) && valeur > 0 ? valeur : 0;
}

/** Lit les lignes de concours de l'API ; `null` si la réponse n'a pas la forme attendue. */
export function lireConcoursAccueil(brut: unknown): LigneConcours[] | null {
  if (!brut || typeof brut !== "object") return null;
  const { concours } = brut as { concours?: unknown };
  if (!Array.isArray(concours)) return null;
  const lignes: LigneConcours[] = [];
  for (const item of concours) {
    if (!item || typeof item !== "object") continue;
    const ligne = item as Record<string, unknown>;
    if (typeof ligne.concours !== "string" || !ligne.concours.trim()) continue;
    lignes.push({
      concours: ligne.concours,
      nb_epreuves: entier(ligne.nb_epreuves),
      nb_corrigees: entier(ligne.nb_corrigees),
    });
  }
  return lignes;
}

export function comparerTuiles(a: Tuile, b: Tuile): number {
  return b.nbEpreuves - a.nbEpreuves || b.nbCorrigees - a.nbCorrigees || comparerBanques(a.libelle, b.libelle);
}

function estDemo(libelle: string): boolean {
  return libelle === "Démo";
}

/** Une tuile par banque affichée (graphies fusionnées), classées. Démo en dernier recours. */
export function tuilesConcours(lignes: readonly LigneConcours[]): Tuile[] {
  const parLibelle = new Map<string, Tuile>();
  for (const ligne of lignes) {
    const libelle = libelleBanque(ligne.concours);
    const deja = parLibelle.get(libelle);
    if (deja) {
      deja.nbEpreuves += ligne.nb_epreuves;
      deja.nbCorrigees += ligne.nb_corrigees;
      continue;
    }
    const famille = familleBanque(ligne.concours);
    const etat = { ...toutSupprimer(), concours: [ligne.concours], ...(famille ? { famille } : {}) };
    parLibelle.set(libelle, {
      libelle,
      concours: ligne.concours,
      ...(famille ? { famille } : {}),
      nbEpreuves: ligne.nb_epreuves,
      nbCorrigees: ligne.nb_corrigees,
      href: hrefFiltres(etat),
    });
  }
  const toutes = [...parLibelle.values()].filter((tuile) => tuile.nbEpreuves > 0);
  const reelles = toutes.filter((tuile) => !estDemo(tuile.libelle));
  return (reelles.length > 0 ? reelles : toutes).sort(comparerTuiles);
}

/** Groupes dans l'ordre des familles ; une banque sans famille va dans « Autres concours ». */
export function groupesTuiles(tuiles: readonly Tuile[]): GroupeTuiles[] {
  const groupes: GroupeTuiles[] = [];
  for (const { id } of FAMILLES) {
    const membres = tuiles.filter((tuile) => tuile.famille === id);
    if (membres.length > 0) {
      groupes.push({ id, libelle: libelleFamille(id), tuiles: [...membres].sort(comparerTuiles) });
    }
  }
  const autres = tuiles.filter((tuile) => !tuile.famille);
  if (autres.length > 0) {
    groupes.push({ id: "autres", libelle: "Autres concours", tuiles: [...autres].sort(comparerTuiles) });
  }
  return groupes;
}
