/**
 * Demande d'explication sur un corrigé ou une question de sujet.
 * Le modèle n'est affiché que s'il se termine par `:free`.
 */

export const DEMANDE_MAX = 2_000;

const ANCRE = /^[0-9]{1,2}[a-z]?$/i;

export type CibleAide = "corrige" | "question";

export type ReponseAide = {
  reponse: string;
  modele: string;
};

export function erreurAide(cible: string, demande: string, ancre: string): string | null {
  if (cible !== "corrige" && cible !== "question") {
    return "Choisissez le corrigé ou une question du sujet.";
  }
  const numero = ancre.trim();
  if (numero && !ANCRE.test(numero)) {
    return "Indiquez un numéro de question, par exemple 2a.";
  }
  const texte = demande.trim();
  if (!texte) return "La question est vide.";
  if (texte.length > DEMANDE_MAX) {
    return `Question trop longue (${DEMANDE_MAX} caractères au plus).`;
  }
  return null;
}

/** Réponse d'aide lisible, ou null si la forme n'est pas un modèle gratuit. */
export function lireReponse(valeur: unknown): ReponseAide | null {
  if (!valeur || typeof valeur !== "object") return null;
  const objet = valeur as { reponse?: unknown; modele?: unknown };
  if (typeof objet.reponse !== "string" || !objet.reponse.trim()) return null;
  if (typeof objet.modele !== "string" || !objet.modele.endsWith(":free")) return null;
  return { reponse: objet.reponse, modele: objet.modele };
}
