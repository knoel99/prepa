// Règles d'affichage et de saisie des dépôts, sans Next (testées par `npm test`).
// Le texte et le verdict viennent de l'API ; ici, seulement ce que la page peut décider seule.

import { slugValide } from "./discussions.ts";

export const CONTENU_MIN = 40;
export const CONTENU_MAX = 100_000;
export const FICHIER_MAX_OCTETS = 8 * 1024 * 1024;

export type StatutDepot = "en_file" | "en_cours" | "note" | "echec";

export type CritereDepot = {
  nom: string;
  poids: number;
  note: number;
  commentaire: string;
};

export type VerdictDepot = {
  moteur: string;
  indicatif: boolean;
  criteres: CritereDepot[];
  score_qualite_20: number;
  note_jury: number | null;
  fidelite: number | null;
  synthese: string;
};

export type DepotResume = {
  id: number;
  epreuve_slug: string;
  voie: string;
  statut: StatutDepot;
  format_source: string;
  nom_fichier: string;
  moteur: string;
  score_qualite_20: number | null;
  note_jury_20: number | null;
  erreur: string;
  cree_le: string;
  note_le: string | null;
};

export type DepotDetail = DepotResume & {
  contenu: string;
  synthese: string;
  verdict: VerdictDepot | null;
};

const RETOUR =
  /^\/compte\/depots(?:\/nouveau(?:\?epreuve=[A-Za-z0-9][A-Za-z0-9_-]{0,159})?|\/[1-9]\d{0,11})?$/;

export function retourDepotSur(puis: string): string {
  return RETOUR.test(puis) ? puis : "/compte/depots";
}

export function hrefDepot(id: number): string {
  return `/compte/depots/${id}`;
}

export function hrefNouveauDepot(slug?: string): string {
  if (!slug || !slugValide(slug)) return "/compte/depots/nouveau";
  return `/compte/depots/nouveau?epreuve=${encodeURIComponent(slug)}`;
}

export function libelleStatut(statut: string): string {
  if (statut === "en_file") return "En file d'attente";
  if (statut === "en_cours") return "Notation en cours";
  if (statut === "note") return "Notée";
  if (statut === "echec") return "Échec de la notation";
  return "État inconnu";
}

export function libelleVoie(voie: string): string {
  if (voie === "ia") return "IA";
  return voie;
}

export function formatNote(valeur: number | null | undefined, decimales = 1): string {
  if (typeof valeur !== "number" || Number.isNaN(valeur)) return "—";
  return valeur.toLocaleString("fr-FR", {
    minimumFractionDigits: decimales,
    maximumFractionDigits: decimales,
  });
}

export function dateDepot(iso: string): string {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return iso;
  return date.toLocaleString("fr-FR", { dateStyle: "medium", timeStyle: "short" });
}

const SUFFIXE_FICHIER = /\.(md|markdown|txt|pdf)$/i;

export function erreurSaisieDepot(saisie: {
  slug: string;
  contenu: string;
  fichier: { size: number; name: string } | null;
}): string | null {
  const slug = saisie.slug.trim();
  if (!slugValide(slug)) return "Indiquez l'épreuve du catalogue (son identifiant).";
  const fichier = saisie.fichier;
  const texte = saisie.contenu.trim();
  if (fichier && texte) return "Envoyez le texte ou un fichier, pas les deux.";
  if (!fichier && !texte) return "Collez la copie ou joignez un fichier Markdown ou PDF.";
  if (fichier) {
    if (fichier.size > FICHIER_MAX_OCTETS) return "Le fichier dépasse 8 Mo.";
    if (!SUFFIXE_FICHIER.test(fichier.name)) {
      return "Joignez un Markdown (.md, .txt) ou un PDF.";
    }
    return null;
  }
  if (texte.length < CONTENU_MIN) {
    return `La copie doit contenir au moins ${CONTENU_MIN} caractères.`;
  }
  if (texte.length > CONTENU_MAX) return `La copie dépasse ${CONTENU_MAX} caractères.`;
  return null;
}

export function messageDepot(corps: unknown, repli: string): string {
  if (corps && typeof corps === "object") {
    const obj = corps as Record<string, unknown>;
    if (typeof obj.detail === "string" && obj.detail) return obj.detail;
    for (const valeur of Object.values(obj)) {
      if (typeof valeur === "string" && valeur) return valeur;
      if (Array.isArray(valeur) && typeof valeur[0] === "string") return valeur[0];
    }
  }
  return repli;
}
