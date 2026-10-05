// Règles d'affichage des discussions, sans dépendance à Next (testées par `npm test`).
// Modèle Discord : la fiche liste les fils, `?doc=discussions&thread=<id>` ouvre un fil.

export const DOC_DISCUSSIONS = "discussions";

/** Bornes de saisie, miroir de apps/api/discussions (models.py, serializers.py). */
export const TITRE_MIN = 3;
export const TITRE_MAX = 200;
export const CORPS_MAX = 10_000;

const SLUG = /^[a-z0-9][a-z0-9_-]*$/i;

export function slugValide(slug: string): boolean {
  return slug.length <= 160 && SLUG.test(slug);
}

/** Lien vers l'onglet Discussions d'une fiche, ou vers un fil précis. */
export function hrefDiscussions(slug: string, fil?: number | null): string {
  const base = `/epreuves/${slug}?doc=${DOC_DISCUSSIONS}`;
  return fil ? `${base}&thread=${fil}` : base;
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

export type SaisieFil = { titre: string; corps: string };

/** Contrôle avant l'appel à l'API. L'API refait la même validation. */
export function erreurSaisieFil(saisie: SaisieFil): string | null {
  const titre = saisie.titre.trim();
  if (titre.length < TITRE_MIN) return "Titre trop court.";
  if (titre.length > TITRE_MAX) return `Titre trop long (${TITRE_MAX} caractères au plus).`;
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
