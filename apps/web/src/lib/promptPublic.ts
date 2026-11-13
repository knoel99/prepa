/**
 * Onglet « Prompt » d'une fiche : de quoi reproduire nos corrigés avec sa propre IA.
 * Le contenu vient de l'API (`/api/catalog/epreuves/<slug>/prompt/`), dérivé côté
 * moteur des vrais prompts ; ici, seulement l'adressage et la mise en texte.
 */
import { LIBELLES_MODE, MODES_CORRIGE, type ModeCorrige } from "./corriges.ts";

export const DOC_PROMPT = "prompt";

export type DocumentPrompt = {
  type: "sujet" | "rapport" | "rapport_anterieur" | "programme";
  libelle: string;
  url: string | null;
  note: string;
};

export type PromptPublic = {
  slug: string;
  documents: DocumentPrompt[];
  prompts: Record<ModeCorrige, string>;
  production: string[];
  conseils: string[];
};

export const TITRE_PROMPT = "Reproduire ce corrigé avec votre IA";

export const CHAPO_PROMPT =
  "Nos corrigés sont rédigés par IA. Joignez les documents ci-dessous à votre assistant, collez le prompt, et vous obtiendrez un corrigé au même format, dans la numérotation du sujet.";

export const USAGE_MODE_PROMPT: Record<ModeCorrige, string> = {
  brut: "Réponses complètes, pour vérifier ou s'autocorriger.",
  guide: "Présentation, indications graduées, solution, méthode, pièges et bilan.",
};

/** Mode demandé (`?mode=`), `brut` par défaut. */
export function modePrompt(demande: string | undefined): ModeCorrige {
  return MODES_CORRIGE.includes(demande as ModeCorrige) ? (demande as ModeCorrige) : "brut";
}

export function hrefPrompt(slug: string, mode?: ModeCorrige): string {
  const base = `/epreuves/${slug}?doc=${DOC_PROMPT}`;
  return mode ? `${base}&mode=${mode}` : base;
}

export function libelleModePrompt(mode: ModeCorrige): string {
  return `Prompt ${LIBELLES_MODE[mode].toLowerCase()}`;
}

/** URL absolue d'un document : un chemin du site devient une adresse complète. */
export function urlAbsolueDocument(url: string, origine: string): string {
  return url.startsWith("/") ? `${origine.replace(/\/$/, "")}${url}` : url;
}

/**
 * Liste des documents en texte simple, prête à copier. La note suit le lien : pour des
 * annales qui contiennent le corrigé officiel (ECRICOME), c'est l'avertissement de n'en
 * joindre que les pages du rapport, qui ne doit pas se perdre à la copie.
 */
export function texteDocuments(documents: DocumentPrompt[], origine: string): string {
  return documents
    .map((doc) => {
      if (doc.url) {
        const lien = `- ${doc.libelle} : ${urlAbsolueDocument(doc.url, origine)}`;
        return doc.note ? `${lien} (${doc.note})` : lien;
      }
      return `- ${doc.libelle} : ${doc.note || "non disponible"}`;
    })
    .join("\n");
}

/** Les étapes arrivent numérotées (« 1. … ») : on retire le numéro pour une <ol>. */
export function etapesProduction(lignes: string[]): { etapes: string[]; notes: string[] } {
  const etapes: string[] = [];
  const notes: string[] = [];
  for (const ligne of lignes) {
    const m = /^\d+\.\s+(.*)$/.exec(ligne);
    if (m) etapes.push(m[1]);
    else notes.push(ligne);
  }
  return { etapes, notes };
}
