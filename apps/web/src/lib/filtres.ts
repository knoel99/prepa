import type { EpreuveList } from "./types";

export type OptionsFiltres = {
  concours: string[];
  filieres: string[];
  matieres: string[];
  annees: number[];
  /** Vrai si au moins une épreuve du catalogue a un corrigé publié. */
  avecCorrige: boolean;
};

export type LectureFiltres = {
  /** Paramètres à transmettre à l'API (année invalide omise). */
  api: Record<string, string | undefined>;
  concours: string;
  filiere: string;
  matiere: string;
  annee: string;
  q: string;
  corrige: boolean;
  actifs: boolean;
  /** `annee` présent mais pas une année sur 4 chiffres : la liste doit rester vide. */
  anneeInvalide: boolean;
};

function texte(sp: Record<string, string | string[] | undefined>, cle: string): string {
  const valeur = sp[cle];
  const brut = Array.isArray(valeur) ? valeur[0] : valeur;
  return brut?.trim() ?? "";
}

function uniquesTries(valeurs: string[]): string[] {
  return [...new Set(valeurs.filter(Boolean))].sort((a, b) => a.localeCompare(b, "fr"));
}

/** Options des listes déroulantes, dérivées des épreuves réellement publiées. */
export function optionsFiltres(epreuves: EpreuveList[]): OptionsFiltres {
  return {
    concours: uniquesTries(epreuves.map((ep) => ep.concours)),
    filieres: uniquesTries(epreuves.map((ep) => ep.filiere)),
    matieres: uniquesTries(epreuves.map((ep) => ep.matiere)),
    annees: [...new Set(epreuves.map((ep) => ep.annee))].sort((a, b) => b - a),
    avecCorrige: epreuves.some((ep) => ep.has_corrige),
  };
}

/** Plus récente des années publiées. Chaîne vide si le catalogue n'en a aucune. */
export function anneeLaPlusRecente(annees: readonly number[]): string {
  if (annees.length === 0) return "";
  return String(Math.max(...annees));
}

/**
 * Année affichée dans le filtre.
 * Sans année dans l'adresse, la plus récente du catalogue.
 * Une année déjà présente dans l'adresse est conservée, même si elle est illisible.
 */
export function anneeRetenue(demandee: string, annees: readonly number[]): string {
  if (demandee !== "") return demandee;
  return anneeLaPlusRecente(annees);
}

/**
 * Année envoyée à la liste du catalogue.
 * Sans année valide, la plus récente. Une année illisible ne retombe pas sur ce
 * défaut : la liste reste vide. Catalogue sans année : pas de filtre.
 */
export function anneePourListe(
  anneeUrl: string,
  anneeInvalide: boolean,
  annees: readonly number[],
): string | undefined {
  if (anneeInvalide) return undefined;
  const retenue = anneeRetenue(anneeUrl, annees);
  return retenue === "" ? undefined : retenue;
}

/** Lit la query string de l'accueil. Seul `corrige=1` active le filtre corrigé. */
export function lireFiltres(
  sp: Record<string, string | string[] | undefined>,
): LectureFiltres {
  const concours = texte(sp, "concours");
  const filiere = texte(sp, "filiere");
  const matiere = texte(sp, "matiere");
  const annee = texte(sp, "annee");
  const q = texte(sp, "q");
  const corrige = texte(sp, "corrige") === "1";
  const anneeInvalide = annee !== "" && !/^\d{4}$/.test(annee);
  const api: Record<string, string | undefined> = {
    concours: concours || undefined,
    filiere: filiere || undefined,
    matiere: matiere || undefined,
    annee: anneeInvalide ? undefined : annee || undefined,
    q: q || undefined,
    corrige: corrige ? "1" : undefined,
  };
  return {
    api,
    concours,
    filiere,
    matiere,
    annee,
    q,
    corrige,
    actifs: Boolean(concours || filiere || matiere || annee || q || corrige),
    anneeInvalide,
  };
}
