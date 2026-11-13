/**
 * Tuiles de concours de l'accueil et section « Les plus vus » (règles pures).
 *
 * Source : `GET /api/catalog/accueil/` (vues sommées par banque, épreuves,
 * épreuves corrigées, fiches les plus vues). Une tuile par libellé de banque,
 * regroupées par famille (`lib/banques.ts`), classées par vues ; à vues égales
 * (déploiement : tout est à 0), par épreuves corrigées, puis par épreuves,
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
import type { EpreuveList } from "./types.ts";

export type LigneConcours = {
  concours: string;
  nb_epreuves: number;
  nb_corrigees: number;
  nb_vues: number;
};

export type Tuile = {
  libelle: string;
  /** Valeur stockée envoyée dans `concours=` (la première vue). */
  concours: string;
  famille?: Famille;
  nbEpreuves: number;
  nbCorrigees: number;
  nbVues: number;
  href: string;
};

export type GroupeTuiles = { id: Famille | "autres"; libelle: string; tuiles: Tuile[] };

export type AccueilVues = { concours: LigneConcours[]; plusVues: EpreuveList[] };

function entier(valeur: unknown): number {
  return typeof valeur === "number" && Number.isInteger(valeur) && valeur > 0 ? valeur : 0;
}

/** Lit la réponse de l'API ; `null` si elle n'a pas la forme attendue. */
export function lireAccueilVues(brut: unknown): AccueilVues | null {
  if (!brut || typeof brut !== "object") return null;
  const { concours, plus_vues: plusVues } = brut as { concours?: unknown; plus_vues?: unknown };
  if (!Array.isArray(concours) || !Array.isArray(plusVues)) return null;
  const lignes: LigneConcours[] = [];
  for (const item of concours) {
    if (!item || typeof item !== "object") continue;
    const ligne = item as Record<string, unknown>;
    if (typeof ligne.concours !== "string" || !ligne.concours.trim()) continue;
    lignes.push({
      concours: ligne.concours,
      nb_epreuves: entier(ligne.nb_epreuves),
      nb_corrigees: entier(ligne.nb_corrigees),
      nb_vues: entier(ligne.nb_vues),
    });
  }
  return { concours: lignes, plusVues: plusVues as EpreuveList[] };
}

export function comparerTuiles(a: Tuile, b: Tuile): number {
  return (
    b.nbVues - a.nbVues ||
    b.nbCorrigees - a.nbCorrigees ||
    b.nbEpreuves - a.nbEpreuves ||
    comparerBanques(a.libelle, b.libelle)
  );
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
      deja.nbVues += ligne.nb_vues;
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
      nbVues: ligne.nb_vues,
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

/** Taille de la section « Les plus vus ». */
export const TAILLE_PLUS_VUS = 6;

/** Fiches vues au moins une fois, la plus vue d'abord ; Démo écartée s'il y a mieux. */
export function plusVus(epreuves: readonly EpreuveList[], taille: number = TAILLE_PLUS_VUS): EpreuveList[] {
  const vues = epreuves.filter((ep) => entier(ep.nb_vues) > 0);
  const reelles = vues.filter((ep) => !estDemo(libelleBanque(ep.concours)));
  return [...(reelles.length > 0 ? reelles : vues)]
    .sort((a, b) => entier(b.nb_vues) - entier(a.nb_vues) || b.annee - a.annee)
    .slice(0, Math.max(0, taille));
}
