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
  nb_copies: number;
  has_corrige: boolean;
  sujet_url: string | null;
  rapport_url: string | null;
}

export interface DocumentMarkdown {
  nom: string;
  type: "sujet" | "rapport" | "programme";
  contenu: string;
}

export interface CopieDetail {
  id: number;
  type: "corrigé" | "copie IA";
  avec_rapport_jury: boolean;
  provider: string;
  model: string;
  published: boolean;
  cout_usd: string | null;
  contenu: string;
  analyse: string;
  meta: Record<string, unknown>;
}

export interface EpreuveDetail extends EpreuveList {
  copies: CopieDetail[];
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
