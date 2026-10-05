// Règles d'affichage des discussions, sans dépendance à Next (testées par `npm test`).
// Modèle Discord : la fiche liste les fils, `?doc=discussions&thread=<id>` ouvre un fil.

import { erreurBlocs } from "./questionBlocs.ts";

export const DOC_DISCUSSIONS = "discussions";

/** Bornes de saisie, miroir de apps/api/discussions (models.py, serializers.py). */
export const TITRE_MIN = 3;
export const TITRE_MAX = 200;
export const CORPS_MAX = 10_000;

const SLUG = /^[a-z0-9][a-z0-9_-]*$/i;

export function slugValide(slug: string): boolean {
  return slug.length <= 160 && SLUG.test(slug);
}

/**
 * Identifiant de titre produit par `ancre()` : minuscules, chiffres, `_`,
 * bloc Latin À-ɏ, segments séparés par un seul tiret.
 */
export const ANCRE_QUESTION_MAX = 500;
const ANCRE_QUESTION = /^[0-9a-z_À-ɏ]+(?:-[0-9a-z_À-ɏ]+)*$/u;

export function ancreQuestionValide(valeur: string): boolean {
  const propre = valeur.trim();
  return propre.length > 0 && propre.length <= ANCRE_QUESTION_MAX && ANCRE_QUESTION.test(propre);
}

/** Ancre lue dans l'adresse. Invalide ou absente : null (on n'accroche rien). */
export function lireAncreQuestion(valeur: string | string[] | undefined | null): string | null {
  const brut = (Array.isArray(valeur) ? valeur[0] : valeur)?.trim() ?? "";
  return ancreQuestionValide(brut) ? brut : null;
}

/** Lien vers l'onglet Discussions d'une fiche, un fil, ou le titre visé. */
export function hrefDiscussions(
  slug: string,
  fil?: number | null,
  ancreQuestion?: string | null,
): string {
  const params = new URLSearchParams();
  params.set("doc", DOC_DISCUSSIONS);
  if (fil) params.set("thread", String(fil));
  if (ancreQuestion) params.set("ancre_question", ancreQuestion);
  return `/epreuves/${slug}?${params}`;
}

/** Le titre de la copie, pour revenir du fil vers le bloc commenté. */
export function hrefAncreCopie(slug: string, ancreQuestion: string): string {
  return `/epreuves/${slug}?doc=copie#${encodeURIComponent(ancreQuestion)}`;
}

/** Un bloc de la copie (`data-bloc`), pour revenir du fil vers la sélection. */
export function hrefBlocCopie(slug: string, bloc: string): string {
  return `/epreuves/${slug}?doc=copie#${encodeURIComponent(bloc)}`;
}

/** Identifiant de fil lu dans l'adresse : entier positif, sinon null. */
export function lireIdFil(valeur: string | string[] | undefined | null): number | null {
  const brut = Array.isArray(valeur) ? valeur[0] : valeur;
  if (typeof brut !== "string" || !/^[1-9][0-9]{0,15}$/.test(brut.trim())) return null;
  const id = Number(brut.trim());
  return Number.isSafeInteger(id) ? id : null;
}

/** L'API n'expose que `auteur_id` : on distingue soi-même, un membre, un compte supprimé. */
export function libelleAuteur(auteurId: number | null, moi: number | null | undefined): string {
  if (auteurId === null) return "Compte supprimé";
  if (moi !== null && moi !== undefined && auteurId === moi) return "Vous";
  return `Membre n° ${auteurId}`;
}

export function libelleNbFils(nombre: number): string {
  return nombre === 1 ? "1 fil" : `${nombre} fils`;
}

export function libelleNbMessages(nombre: number): string {
  return nombre === 1 ? "1 message" : `${nombre} messages`;
}

/** Nombre de fils d'une épreuve d'après `GET compteurs/` (0 si absente ou valeur illisible). */
export function nbFils(compteurs: Record<string, unknown> | null | undefined, slug: string): number {
  const valeur = compteurs?.[slug];
  return typeof valeur === "number" && Number.isInteger(valeur) && valeur > 0 ? valeur : 0;
}

/** Date courte en heure de Paris, stable entre serveur et navigateur. */
export function dateCourte(iso: string): string {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "";
  return new Intl.DateTimeFormat("fr-FR", {
    timeZone: "Europe/Paris",
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(date);
}

export type SaisieFil = { titre: string; corps: string; ancreQuestion?: string; blocs?: string };

/** Contrôle avant l'appel à l'API. L'API refait la même validation. */
export function erreurSaisieFil(saisie: SaisieFil): string | null {
  const titre = saisie.titre.trim();
  if (titre.length < TITRE_MIN) return "Titre trop court.";
  if (titre.length > TITRE_MAX) return `Titre trop long (${TITRE_MAX} caractères au plus).`;
  const ancre = (saisie.ancreQuestion ?? "").trim();
  if (ancre && !ancreQuestionValide(ancre)) return "Ancre de question invalide.";
  const blocs = erreurBlocs(saisie.blocs ?? "");
  if (blocs) return blocs;
  return erreurCorps(saisie.corps);
}

export function erreurCorps(corps: string): string | null {
  const propre = corps.trim();
  if (!propre) return "Le message est vide.";
  if (propre.length > CORPS_MAX) return `Message trop long (${CORPS_MAX} caractères au plus).`;
  return null;
}

/** Premier message d'erreur lisible d'une réponse DRF (`detail`, ou `{champ: [msg]}`). */
export function messageErreurApi(corps: unknown, repli: string): string {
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
