/**
 * Sujets d'entraînement inédits. Maths A et Maths B sont les épreuves
 * que le moteur `generer-sujet` sait calibrer. Les années sont des styles
 * de session (le millésime du programme change après 2022).
 */

export const ETIQUETTE = "Sujet d'entraînement inédit — non officiel";

export const EPREUVES = [
  { valeur: "A", libelle: "Maths A — X-ENS, filière MP" },
  { valeur: "B", libelle: "Maths B — X, filière MP-MPI" },
] as const;

export const ANNEES = [2026, 2024, 2022, 2020] as const;

const SLUG = /^[a-f0-9]{32}$/;
const ENSUITE =
  /^\/(?:entrainement(?:\/[a-f0-9]{32})?|tarifs)$|^\/epreuves\/[a-z0-9][a-z0-9_-]{0,158}(?:\?doc=(?:sujet|copie|corrige))?$/i;

export type SujetResume = {
  slug: string;
  epreuve: string;
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
  theme: string;
  mode: string;
  etiquette: string;
  cree_le: string;
};

export type SujetDetail = SujetResume & {
  contenu: string;
  copie: string;
  notice: string;
  cle_sujet: string;
};

export type PartieInedit = "sujet" | "copie" | "notice";

export function erreurDemande(epreuve: string, annee: string, theme: string): string | null {
  if (!EPREUVES.some((ligne) => ligne.valeur === epreuve)) {
    return "Choisissez Maths A ou Maths B.";
  }
  if (!(ANNEES as readonly number[]).includes(Number(annee))) {
    return "Choisissez une session de style proposée.";
  }
  if (theme.trim().length > 200) return "Le thème est trop long (200 caractères).";
  return null;
}

/** Retour après connexion : entraînement, fiche ou tarifs. Jamais une URL externe. */
export function destinationApresCompte(brut: string): string {
  const valeur = brut.trim();
  return ENSUITE.test(valeur) ? valeur : "/compte";
}

export function libelleMode(mode: string): string {
  if (mode === "moteur") return "Produit par le moteur";
  if (mode === "openrouter") return "Rédigé par un modèle";
  return "Exemple hors-ligne";
}

/** X reste X : Maths B n'est pas une épreuve X-ENS. */
export function libelleConcoursInedit(concours: string): string {
  if (concours === "X" || concours === "X-ENS") return concours;
  return concours.trim();
}

export function partieDemandee(
  brut: string | undefined,
  dispo: { copie: boolean; notice: boolean },
): PartieInedit {
  if (brut === "copie" && dispo.copie) return "copie";
  if (brut === "notice" && dispo.notice) return "notice";
  return "sujet";
}

export function slugInedit(valeur: string): boolean {
  return SLUG.test(valeur);
}

export function hrefPartie(slug: string, partie: PartieInedit): string {
  if (!SLUG.test(slug) || partie === "sujet") return `/entrainement/${slug}`;
  return `/entrainement/${slug}?partie=${partie}`;
}

function lireChaine(valeur: unknown): string | null {
  return typeof valeur === "string" ? valeur : null;
}

export function lireResume(valeur: unknown): SujetResume | null {
  if (!valeur || typeof valeur !== "object") return null;
  const objet = valeur as Record<string, unknown>;
  const slug = lireChaine(objet.slug);
  const matiere = lireChaine(objet.matiere);
  const concours = lireChaine(objet.concours);
  const filiere = lireChaine(objet.filiere);
  const mode = lireChaine(objet.mode);
  const etiquette = lireChaine(objet.etiquette);
  const cree = lireChaine(objet.cree_le);
  const epreuve = lireChaine(objet.epreuve);
  const theme = lireChaine(objet.theme);
  if (
    !slug ||
    !SLUG.test(slug) ||
    !matiere ||
    !concours ||
    !filiere ||
    !mode ||
    !etiquette ||
    !cree ||
    !epreuve ||
    theme === null ||
    typeof objet.annee !== "number"
  ) {
    return null;
  }
  return {
    slug,
    epreuve,
    concours,
    filiere,
    matiere,
    annee: objet.annee,
    theme,
    mode,
    etiquette,
    cree_le: cree,
  };
}

export function lirePageSujets(valeur: unknown): SujetResume[] | null {
  if (!valeur || typeof valeur !== "object") return null;
  const resultats = (valeur as { results?: unknown }).results;
  if (!Array.isArray(resultats)) return null;
  const sujets: SujetResume[] = [];
  for (const ligne of resultats) {
    const sujet = lireResume(ligne);
    if (!sujet) return null;
    sujets.push(sujet);
  }
  return sujets;
}

export function lireDetail(valeur: unknown): SujetDetail | null {
  const resume = lireResume(valeur);
  if (!resume || !valeur || typeof valeur !== "object") return null;
  const objet = valeur as Record<string, unknown>;
  const contenu = lireChaine(objet.contenu);
  const copie = lireChaine(objet.copie);
  const notice = lireChaine(objet.notice);
  const cle = lireChaine(objet.cle_sujet);
  if (contenu === null || copie === null || notice === null || !cle?.startsWith("inedits/")) {
    return null;
  }
  if (cle.split("/").includes("annales")) return null;
  return { ...resume, contenu, copie, notice, cle_sujet: cle };
}
