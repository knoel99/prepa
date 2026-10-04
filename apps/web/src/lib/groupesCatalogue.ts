import { etiquetteCopieCommentee } from "./copiesAffichage.ts";
import type { EpreuveList } from "./types";

export type GroupeFamille = {
  /** Concours : la famille de la ligne, comme un groupe du tableau. */
  famille: string;
  epreuves: EpreuveList[];
};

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
      epreuves: [...liste].sort(
        (a, b) =>
          b.annee - a.annee ||
          a.matiere.localeCompare(b.matiere, "fr") ||
          a.filiere.localeCompare(b.filiere, "fr"),
      ),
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
 */
export function familleOuverte(epreuves: readonly EpreuveList[]): boolean {
  return epreuves.some((ep) => etiquetteCopieCommentee(ep) !== null);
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
