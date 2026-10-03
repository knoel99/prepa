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
