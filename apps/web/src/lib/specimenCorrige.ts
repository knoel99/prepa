// Spécimen de corrigé guidé de l'accueil — serveur uniquement (node:fs via fixturesDemo).
//
// Quatre tranches exactes des fixtures de démonstration (question 2a), rendues
// par le même `htmlCopie` que la fiche. La question 3 est écartée : sa figure
// passe par /figures/corriges/demo_…, que la production ne sert pas.

import { lireFixtureDemo } from "./fixturesDemo.ts";
import { htmlCopie } from "./htmlCopie.ts";

export const FICHIERS_SPECIMEN = {
  sujet: "sujet_demo_mp_maths-a_2024.md",
  rapport: "rapport_demo_mp_maths-a_2024.md",
  corrige: "corrige-guide_demo_mp_maths-a_2024.md",
} as const;

export const QUESTION_SPECIMEN = "Question 2a";

/** Sous-chaîne exacte, du repère `debut` (inclus si demandé) jusqu'à `fin` (exclu). Lève si un repère manque. */
export function tranche(texte: string, debut: string, fin: string, avecDebut = false): string {
  const i = texte.indexOf(debut);
  if (i < 0) throw new Error(`Repère absent : ${debut}`);
  const j = texte.indexOf(fin, i + debut.length);
  if (j < 0) throw new Error(`Repère absent : ${fin}`);
  return texte.slice(avecDebut ? i : i + debut.length, j).trim();
}

export type SpecimenSource = { notations: string; enonce: string; corrige: string; jury: string };

/** Les quatre pièces du spécimen, tirées des trois fichiers de démonstration. */
export function specimenDepuis(sujet: string, rapport: string, corrige: string): SpecimenSource {
  return {
    notations: tranche(sujet, "Dans tout le problème", "\n\n## Partie I", true),
    enonce: tranche(sujet, "**Question 2a.** ", "\n\n**Question 2b"),
    corrige: tranche(corrige, "### Question 2a\n", "\n### Question 2b"),
    jury: tranche(rapport, "**Question 2a.** ", "\n\n**Question 2b"),
  };
}

export type SpecimenHtml = SpecimenSource & { question: typeof QUESTION_SPECIMEN };

let memoire: SpecimenHtml | null | undefined;

/**
 * HTML prêt à poser, mêmes rendus que la fiche (corrigé en mode guidé).
 * Aucun `slug` : pas de lien « Commenter ». `null` si les fixtures sont illisibles.
 */
export function lireSpecimen(): SpecimenHtml | null {
  if (memoire !== undefined) return memoire;
  try {
    const source = specimenDepuis(
      lireFixtureDemo(FICHIERS_SPECIMEN.sujet),
      lireFixtureDemo(FICHIERS_SPECIMEN.rapport),
      lireFixtureDemo(FICHIERS_SPECIMEN.corrige),
    );
    memoire = {
      question: QUESTION_SPECIMEN,
      notations: htmlCopie(source.notations),
      enonce: htmlCopie(source.enonce),
      corrige: htmlCopie(source.corrige, { guide: true }),
      jury: htmlCopie(source.jury),
    };
  } catch {
    memoire = null;
  }
  return memoire;
}
