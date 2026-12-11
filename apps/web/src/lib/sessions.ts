import { disciplinesPubliees, type Discipline, type FicheInstantane } from "./recherche.ts";

const EMOJIS_DISCIPLINES = {
  maths: "📐",
  physique: "🔭",
  chimie: "🧪",
  informatique: "💻",
  ingenieur: "⚙️",
  biologie: "🌿",
  sante: "🩺",
  lettres: "📚",
  langues: "🌐",
  culture: "💡",
  arts: "🎨",
  histoire: "🗺️",
  economie: "⚖️",
  autres: "📄",
} satisfies Record<Discipline, string>;

/** Emoji de la première discipline connue de l'épreuve dans la table de l'API. */
export function emojiMatiere(fiche: Pick<FicheInstantane, "disciplines">): string {
  const [discipline = "autres"] = disciplinesPubliees(fiche);
  return EMOJIS_DISCIPLINES[discipline];
}

export const COCHES_CORRIGE = {
  disponible: { symbole: "✓", libelle: "Corrigé IA disponible" },
  relu: { symbole: "✓✓", libelle: "Corrigé relu par une autre IA" },
} as const;

export type EtatCorrigeSession = keyof typeof COCHES_CORRIGE;

export function etatCorrigeSession(
  fiche: Pick<FicheInstantane, "corrige_brut" | "corrige_guide" | "corrige_relu">,
): EtatCorrigeSession | null {
  if (!fiche.corrige_brut && !fiche.corrige_guide) return null;
  return fiche.corrige_relu === true ? "relu" : "disponible";
}
