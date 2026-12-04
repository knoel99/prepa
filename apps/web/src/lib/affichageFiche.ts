/** Affichage d'un document de la fiche (Sujet, Rapport, Corrigé IA). */

/** Ancre du corps du document (vue Lecture ou Source). */
export const ANCRE_MARKDOWN = "corps-markdown";

export type LienPdf = { href: string; label: string };

export function estMp3(url: string): boolean {
  try {
    return new URL(url).pathname.toLowerCase().endsWith(".mp3");
  } catch {
    return false;
  }
}

/**
 * Hôte d'un lien externe (énoncé, rapport du jury), sans `www.` :
 * « vmaths.fr », « ens.psl.eu ». La plupart des énoncés anciens viennent
 * d'une archive publique, pas de la banque : on nomme le site réel.
 * URL illisible : « site externe ».
 */
export function hoteDocument(url: string): string {
  try {
    const hote = new URL(url).hostname.replace(/^www\./, "");
    return hote || "site externe";
  } catch {
    return "site externe";
  }
}
