/**
 * Mode IA écrit : demander par écrit, dans un chat, une rédaction des
 * blocs choisis (issue #87).
 *
 * Les ids sont ceux de #85, lus par `QuestionBlocs` (`detail.ids`).
 * Ce n'est pas le mode humain (#86) ni une question étudiante (#88) :
 * on n'écrit pas `DiscussionThread.blocs` ni `ancre_question`, et on ne
 * réécrit pas le Markdown source. Pas de badge public.
 */

import { normaliserBlocs } from "./questionBlocs.ts";

/** Miroir de `discussions.models.DEMANDE_MAX` (`CORPS_MAX`). */
export const DEMANDE_MAX = 10_000;

export type RoleRedaction = "personne" | "ia";

export type MessageRedaction = {
  id: number;
  role: RoleRedaction;
  corps: string;
};

export type EtatRedaction = {
  erreur?: string;
  info?: string;
  /** Ids de la sélection : une réponse d'un autre tour est ignorée. */
  session?: string;
  redactionId?: number;
  messages?: MessageRedaction[];
  /** Dernière proposition écrite, à poser dans le bloc. */
  brouillon?: string;
  saisie?: { demande?: string; contenu?: string; blocs?: string };
};

export type SaisieDemande = {
  blocs: string;
  demande: string;
};

/** Contrôle avant l'appel. L'API refait blocs et demande. */
export function erreurDemande(saisie: SaisieDemande): string | null {
  const blocs = normaliserBlocs(saisie.blocs);
  if (!blocs.ok) return blocs.erreur;
  if (blocs.ids.length === 0) return "Sélectionnez au moins un bloc.";
  const demande = saisie.demande.trim();
  if (!demande) return "La demande est vide.";
  if (demande.length > DEMANDE_MAX) {
    return `Demande trop longue (${DEMANDE_MAX} caractères au plus).`;
  }
  return null;
}

/** Dernier texte écrit par l'IA, ou chaîne vide. */
export function brouillonDepuis(messages: readonly { role: string; corps: string }[]): string {
  for (let i = messages.length - 1; i >= 0; i -= 1) {
    const message = messages[i];
    if (message && message.role === "ia" && message.corps.trim()) return message.corps;
  }
  return "";
}

/** Messages renvoyés par l'API, ou null si la forme est illisible. */
export function messagesRedaction(valeur: unknown): MessageRedaction[] | null {
  if (!Array.isArray(valeur)) return null;
  const messages: MessageRedaction[] = [];
  for (const item of valeur) {
    if (!item || typeof item !== "object") return null;
    const brut = item as { id?: unknown; role?: unknown; corps?: unknown };
    if (typeof brut.id !== "number" || !Number.isSafeInteger(brut.id) || brut.id <= 0) return null;
    if (brut.role !== "personne" && brut.role !== "ia") return null;
    if (typeof brut.corps !== "string") return null;
    messages.push({ id: brut.id, role: brut.role, corps: brut.corps });
  }
  return messages;
}
