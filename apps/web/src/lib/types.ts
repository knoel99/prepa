export interface EpreuveList {
  slug: string;
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
  has_sujet: boolean;
  has_rapport: boolean;
  nb_copies: number;
  has_corrige: boolean;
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

export interface EpreuveDetail {
  slug: string;
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
  has_sujet: boolean;
  has_rapport: boolean;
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
