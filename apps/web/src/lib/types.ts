// Miroir manuel du schéma OpenAPI de l'API (source de vérité : /api/docs/, drf-spectacular).
// À toute évolution des serializers Django, comparer avec /api/schema/ avant de modifier ici.
// ponytail: types à la main, passer à openapi-typescript si le contrat bouge souvent.

export interface EpreuveList {
  slug: string;
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
  has_sujet: boolean;
  has_rapport: boolean;
  has_sujet_markdown: boolean;
  has_rapport_markdown: boolean;
  has_sujet_pdf: boolean;
  has_rapport_pdf: boolean;
  has_copie_markdown: boolean;
  has_copie_pdf: boolean;
  /** Variantes enregistrées. Le catalogue n'en fait qu'un lien, sans leur corps. */
  copies_commentees: CopieCommentee[];
  nb_copies: number;
  has_corrige: boolean;
  /** Corrigé brut publié (`nature=corrige_brut`). Absent : réponse antérieure. */
  has_corrige_brut?: boolean;
  /** Corrigé guidé publié (`nature=corrige_guide`). */
  has_corrige_guide?: boolean;
  /** Exports du corrigé (`corriges/<slug>/<mode>.pdf|.tex` dans le store). Absent : faux. */
  has_corrige_brut_pdf?: boolean;
  has_corrige_brut_tex?: boolean;
  has_corrige_guide_pdf?: boolean;
  has_corrige_guide_tex?: boolean;
  /** Sujet transcrit en LaTeX (`annales/<slug>/sujet.tex` dans le store). Absent : faux. */
  has_sujet_tex?: boolean;
  sujet_url: string | null;
  rapport_url: string | null;
  /** Visiteurs uniques de la fiche (fenêtre de 30 min). Absent : réponse antérieure. */
  nb_vues?: number;
}

export interface CopieCommentee {
  variante: string;
  cle_md: string | null;
  cle_pdf: string | null;
}

/** Ce que publie la ligne (`GeneratedCopy.nature`, docs/CORRIGES.md). */
export type NatureCopie = "copie" | "corrige_brut" | "corrige_guide";

export interface CopieDetail {
  id: number;
  type: "corrigé" | "copie IA";
  /** Absent sur une réponse antérieure au champ : vaut `copie`. */
  nature?: NatureCopie;
  avec_rapport_jury: boolean;
  provider: string;
  model: string;
  published: boolean;
  cout_usd: string | null;
  /** Le corps n'est pas dans ce JSON. Vrai si `Trim(contenu)` n'est pas vide. */
  a_texte: boolean;
  /** Date de la validation active. Null ou absent : pas de badge. */
  validation?: { validee_le: string } | null;
}

export interface EpreuveDetail extends EpreuveList {
  copies: CopieDetail[];
  historique_corrige?: HistoriqueCorrige | null;
  /** Clé du PDF, toujours ``annales/<concours>/<filière>/<matière>/<année>/….pdf``. */
  cle_sujet_pdf?: string | null;
  cle_rapport_pdf?: string | null;
}

export interface HistoriqueCorrige {
  dossier: string;
  date: string | null;
  modele: string | null;
}

export interface Paginated<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface ApiError {
  detail?: string;
  [key: string]: unknown;
}

// --- Discussions (/api/catalog/discussions/, apps/api/discussions/serializers.py) ---

/** Fil d'une épreuve. `nb_messages` ne compte que les messages visibles. */
export interface DiscussionFil {
  id: number;
  epreuve_slug: string;
  titre: string;
  /** Id du titre visé (`h2`, `h3` ou `h4`). Vide : le fil porte sur l'épreuve entière. */
  ancre_question: string;
  /** Ids `data-bloc` visés (`l12`, `l13-17`), ordre du document. Vide : pas une sélection. */
  blocs: string[];
  /** Null si le compte a été supprimé. Pas de pseudonyme côté API. */
  auteur_id: number | null;
  cree_a: string;
  dernier_message_a: string;
  nb_messages: number;
}

export interface DiscussionMessage {
  id: number;
  thread_id: number;
  auteur_id: number | null;
  corps: string;
  cree_a: string;
}

/** `GET compteurs/` : slug → nombre de fils visibles. Les épreuves sans fil sont absentes. */
export type CompteursDiscussions = Record<string, number>;
