export const LICENCE_SUJET_MINES_PONTS = "https://creativecommons.org/licenses/by-nc-nd/4.0/";

export function attributionApercuSujet(concours: string, annee: number): string | null {
  // Licence publiée par le GIP pour les sujets du lot Mines-Ponts 2026.
  return concours === "Mines-Ponts" && annee === 2026 ? "GIP CCMP · CC BY-NC-ND 4.0" : null;
}
