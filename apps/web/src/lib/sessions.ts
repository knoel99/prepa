import { disciplinesPubliees, type Discipline, type FicheInstantane } from "./recherche.ts";

const EMOJIS_DISCIPLINES = {
  maths: "π",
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

/**
 * Drapeau par mot du slug de matière (`anglais-lv1`, `reponses-courtes-en-persan`).
 * Langues anciennes : 🏛️ ; langues régionales et sans drapeau évident : pas d'entrée (🌐).
 */
const DRAPEAUX_LANGUES: Record<string, string> = {
  anglais: "🇬🇧", allemand: "🇩🇪", espagnol: "🇪🇸", italien: "🇮🇹", portugais: "🇵🇹",
  russe: "🇷🇺", polonais: "🇵🇱", chinois: "🇨🇳", mandarin: "🇨🇳", japonais: "🇯🇵",
  arabe: "🇸🇦", hebreu: "🇮🇱", turc: "🇹🇷", persan: "🇮🇷", hindi: "🇮🇳",
  swahili: "🇹🇿", wolof: "🇸🇳", peul: "🇬🇳", mandingue: "🇲🇱",
  latin: "🏛️", latine: "🏛️", latins: "🏛️", grec: "🏛️", grecque: "🏛️", grecs: "🏛️",
};

/** Drapeau de la seule langue nommée par la matière ; aucune ou plusieurs : `undefined`. */
export function drapeauLangue(matiere: string): string | undefined {
  const mots = matiere.toLowerCase().split(/[^a-z]+/);
  // Le grec moderne a un pays ; le grec des concours de lettres est ancien.
  const drapeaux = new Set(
    mots.flatMap((mot) => (mot === "moderne" && mots.includes("grec") ? ["🇬🇷"] : DRAPEAUX_LANGUES[mot] ?? [])),
  );
  if (drapeaux.has("🇬🇷")) drapeaux.delete("🏛️");
  return drapeaux.size === 1 ? [...drapeaux][0] : undefined;
}

/** Emoji de la première discipline connue de l'épreuve dans la table de l'API ; drapeau pour une langue. */
export function emojiMatiere(fiche: Pick<FicheInstantane, "disciplines"> & { matiere?: string }): string {
  const [discipline = "autres"] = disciplinesPubliees(fiche);
  return (discipline === "langues" && fiche.matiere && drapeauLangue(fiche.matiere)) || EMOJIS_DISCIPLINES[discipline];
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
