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

export interface UserMe {
  id: number;
  username: string;
  email: string;
  filiere: string;
}

export interface Offre {
  code: string;
  libelle: string;
  prix_eur: string;
  jetons_mensuels: number;
  est_gratuite: boolean;
}

export interface MonPlan {
  offre: Offre;
  statut: string;
  periode_fin: string | null;
  jetons: number;
}

export interface Message {
  id: number;
  role: "user" | "assistant";
  contenu: string;
  jetons: number;
  created_at: string;
}

export interface Conversation {
  id: number;
  titre: string;
  epreuve: string | null;
  created_at: string;
  updated_at: string;
  messages: Message[];
}

export interface ApiError {
  detail?: string;
  solde?: number;
  requis?: number;
  [key: string]: unknown;
}