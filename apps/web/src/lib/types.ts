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
  /** Corrigé brut publié (`nature=corrige_brut`). */
  has_corrige_brut: boolean;
  /** Corrigé guidé publié (`nature=corrige_guide`). */
  has_corrige_guide: boolean;
  /** Exports du corrigé (`corriges/<slug>/<mode>.pdf|.tex` dans le store). */
  has_corrige_brut_pdf: boolean;
  has_corrige_brut_tex: boolean;
  has_corrige_guide_pdf: boolean;
  has_corrige_guide_tex: boolean;
  /** Sujet transcrit en LaTeX (`annales/<slug>/sujet.tex` dans le store). */
  has_sujet_tex: boolean;
  sujet_url: string | null;
  sujet_provenance?: string | null;
  documents_complementaires?: { onglet: "sujet" | "rapport"; libelle: string; url: string }[];
  rapport_url: string | null;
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
  nature: NatureCopie;
  avec_rapport_jury: boolean;
  provider: string;
  model: string;
  published: boolean;
  cout_usd: string | null;
  /** Le corps n'est pas dans ce JSON. Vrai si `Trim(contenu)` n'est pas vide. */
  a_texte: boolean;
}

export interface EpreuveDetail extends EpreuveList {
  filiere_libelle: string;
  matiere_libelle: string;
  copies: CopieDetail[];
  /** Révision publiée sur le dépôt public ; `null` sans corrigé publié. */
  historique_corrige: HistoriqueCorrige | null;
  /** Clé du PDF, toujours `annales/<concours>/<filière>/<matière>/<année>/<rôle>.pdf` (calculée par l'API). */
  cle_sujet_pdf: string;
  cle_rapport_pdf: string;
}

export interface HistoriqueCorrige {
  interventions?: { signature: string; date: string | null; session: string | null }[];
  signature?: string;
  date_signature?: string | null;
  couverture?: "partiel";
  dossier: string;
  date: string | null;
  modele: string | null;
}

export interface ApiError {
  detail?: string;
  [key: string]: unknown;
}
