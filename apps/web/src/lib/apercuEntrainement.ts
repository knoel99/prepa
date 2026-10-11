/**
 * Aperçu anonyme de /entrainement. Le texte est un extrait du sujet de
 * démonstration déjà versionné dans le catalogue : rien n'est inventé,
 * et aucun modèle n'est appelé.
 */

import { readFileSync } from "node:fs";
import { join } from "node:path";

export const SLUG_SUJET_EXEMPLE = "demo_mp_maths-a_2024";

export const FICHIER_SUJET_EXEMPLE =
  "apps/api/catalog/fixtures/demo/sujet_demo_mp_maths-a_2024.md";

export const PROMESSE_APERCU =
  "Un compte suffit pour générer un sujet inédit au format du concours et le retrouver ici.";

export const HREF_CONNEXION_ENTRAINEMENT = "/compte/connexion?ensuite=/entrainement";

export const HREF_INSCRIPTION_ENTRAINEMENT = "/compte/inscription?ensuite=/entrainement";

const COUPE_SUITE = "\n**Question 2";

export type ApercuSujet = {
  extrait: string;
  titre: string;
  slug: string;
  fichier: string;
  mention: string;
};

const NOM_SUJET = "sujet_demo_mp_maths-a_2024.md";

let memoire: string | null = null;

/**
 * Corps Markdown du sujet d'exemple.
 * Chemin littéral : `npm test` et `next start` partent de apps/web,
 * un lancement depuis la racine du dépôt reste couvert.
 */
export function lireSujetExemple(): string {
  if (memoire !== null) return memoire;
  try {
    memoire = readFileSync(join(process.cwd(), "../api/catalog/fixtures/demo", NOM_SUJET), "utf8");
  } catch {
    memoire = readFileSync(join(process.cwd(), "apps/api/catalog/fixtures/demo", NOM_SUJET), "utf8");
  }
  return memoire;
}

/** Titre `#` du sujet, tel qu'il est écrit dans le fichier. */
export function titreSujet(markdown: string): string {
  const ligne = markdown.split("\n").find((candidat) => candidat.startsWith("# "));
  const titre = ligne?.slice(2).trim() ?? "";
  if (!titre) throw new Error("Le sujet d'exemple n'a pas de titre.");
  return titre;
}

/**
 * Début du sujet, coupé avant la question 2. Le résultat est un préfixe
 * exact du Markdown source.
 */
export function extraitPartiel(markdown: string): string {
  const index = markdown.indexOf(COUPE_SUITE);
  if (index <= 0) throw new Error("Le sujet d'exemple n'a pas de question 2 à couper.");
  const extrait = `${markdown.slice(0, index).trimEnd()}\n`;
  if (!extrait.includes("**Question 1.**")) {
    throw new Error("L'extrait ne reprend pas la question 1.");
  }
  return extrait;
}

export function apercuDepuis(markdown: string): ApercuSujet {
  const extrait = extraitPartiel(markdown);
  const titre = titreSujet(markdown);
  return {
    extrait,
    titre,
    slug: SLUG_SUJET_EXEMPLE,
    fichier: FICHIER_SUJET_EXEMPLE,
    mention: `Aperçu partiel. Source : « ${titre} », catalogue ${SLUG_SUJET_EXEMPLE}.`,
  };
}

export function apercuSujetExemple(): ApercuSujet {
  return apercuDepuis(lireSujetExemple());
}
