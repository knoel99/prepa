import { etiquetteCopieCommentee } from "./copiesAffichage.ts";
import type { EpreuveList } from "./types";

export type GroupeFamille = {
  /** Concours : la famille de la ligne, comme un groupe du tableau. */
  famille: string;
  epreuves: EpreuveList[];
};

/** Année décroissante, puis matière, puis filière. */
function comparerEpreuves(a: EpreuveList, b: EpreuveList): number {
  return (
    b.annee - a.annee ||
    a.matiere.localeCompare(b.matiere, "fr") ||
    a.filiere.localeCompare(b.filiere, "fr")
  );
}

function aUneCopieCommentee(ep: EpreuveList): boolean {
  return etiquetteCopieCommentee(ep) !== null;
}

/**
 * Groupe les épreuves déjà filtrées par concours.
 * Démo en dernier. Dans un groupe : année décroissante, puis matière.
 */
export function grouperParFamille(epreuves: readonly EpreuveList[]): GroupeFamille[] {
  const groupes = new Map<string, EpreuveList[]>();
  for (const ep of epreuves) {
    const liste = groupes.get(ep.concours) ?? [];
    liste.push(ep);
    groupes.set(ep.concours, liste);
  }
  return [...groupes.entries()]
    .map(([famille, liste]) => ({
      famille,
      epreuves: [...liste].sort(comparerEpreuves),
    }))
    .sort((a, b) => {
      const demo = Number(a.famille === "Démo") - Number(b.famille === "Démo");
      if (demo !== 0) return demo;
      return a.famille.localeCompare(b.famille, "fr");
    });
}

/**
 * Une famille s'ouvre si elle contient une copie commentée.
 * Les autres restent un en-tête et un effectif.
 * L'annuaire entier ne s'en sert pas : ses concours partent repliés.
 */
export function familleOuverte(epreuves: readonly EpreuveList[]): boolean {
  return epreuves.some(aUneCopieCommentee);
}

export type AnnuaireEntier = {
  /** Épreuves qui ont une copie commentée. */
  avecCopie: EpreuveList[];
  /** Autres épreuves de l'année la plus récente du catalogue. */
  recentes: EpreuveList[];
  /** Chaque concours, y compris les épreuves déjà placées en surbrillance. */
  familles: GroupeFamille[];
};

/**
 * Annuaire sans filtre d'année.
 * Deux surbrillances, puis les concours. Une épreuve mise en avant
 * reste dans le concours replié.
 * « Récentes » : l'année la plus récente du catalogue, hors premier bloc.
 */
export function organiserAnnuaireEntier(epreuves: readonly EpreuveList[]): AnnuaireEntier {
  const avecCopie = epreuves.filter(aUneCopieCommentee).sort(comparerEpreuves);
  const deja = new Set(avecCopie.map((ep) => ep.slug));
  const anneeRecente = epreuves.reduce<number | null>(
    (max, ep) => (max === null || ep.annee > max ? ep.annee : max),
    null,
  );
  const recentes =
    anneeRecente === null
      ? []
      : epreuves
          .filter((ep) => ep.annee === anneeRecente && !deja.has(ep.slug))
          .sort(comparerEpreuves);
  return {
    avecCopie,
    recentes,
    familles: grouperParFamille(epreuves),
  };
}

/** Voisines dans la même famille, dans l'ordre du tableau groupé. */
export function voisinesDansLaFamille(
  epreuves: readonly EpreuveList[],
  slug: string,
): { precedente: EpreuveList | null; suivante: EpreuveList | null } {
  const courante = epreuves.find((ep) => ep.slug === slug);
  if (!courante) return { precedente: null, suivante: null };
  const liste =
    grouperParFamille(epreuves.filter((ep) => ep.concours === courante.concours))[0]?.epreuves ??
    [];
  const index = liste.findIndex((ep) => ep.slug === slug);
  if (index < 0) return { precedente: null, suivante: null };
  return {
    precedente: index > 0 ? (liste[index - 1] ?? null) : null,
    suivante: index < liste.length - 1 ? (liste[index + 1] ?? null) : null,
  };
}
