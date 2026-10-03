import type { EpreuveList } from "./types";

export type OptionsFiltres = {
  concours: string[];
  filieres: string[];
  matieres: string[];
  annees: number[];
  /** Vrai si au moins une épreuve du catalogue a un corrigé publié. */
  avecCorrige: boolean;
};

export type CleFiltre = "concours" | "filiere" | "matiere" | "annee";

/** État d'adresse des filtres. Les listes vides veulent dire « pas de contrainte ». */
export type EtatFiltres = {
  concours: string[];
  filiere: string[];
  matiere: string[];
  /** Années explicites. Vide : l'accueil retombe sur la plus récente, sans tag. */
  annees: string[];
  q: string;
  corrige: boolean;
};

export type TagFiltre = {
  cle: CleFiltre | "q" | "corrige";
  valeur: string;
  libelle: string;
};

export type LectureFiltres = {
  /** Paramètres à transmettre à l'API. Une clé n'est posée que s'il y a une seule valeur. */
  api: Record<string, string | undefined>;
  concours: string[];
  filiere: string[];
  matiere: string[];
  /**
   * Première année lue, ou chaîne vide.
   * Le défaut d'accueil (aucun paramètre `annee`) s'appuie sur cette chaîne.
   * Toutes les valeurs répétées sont dans `annees`.
   */
  annee: string;
  annees: string[];
  q: string;
  corrige: boolean;
  actifs: boolean;
  /** Au moins une année demandée, et aucune n'est sur 4 chiffres. */
  anneeInvalide: boolean;
};

const CLES_FILTRE: readonly CleFiltre[] = ["concours", "filiere", "matiere", "annee"];

function uniques(valeurs: readonly string[]): string[] {
  const vus = new Set<string>();
  const sortie: string[] = [];
  for (const item of valeurs) {
    const valeur = item.trim();
    if (!valeur || vus.has(valeur)) continue;
    vus.add(valeur);
    sortie.push(valeur);
  }
  return sortie;
}

function lireValeurs(
  sp: Record<string, string | string[] | undefined>,
  cle: string,
): string[] {
  const brut = sp[cle];
  const liste = Array.isArray(brut) ? brut : brut ? [brut] : [];
  return uniques(liste);
}

function uniquesTries(valeurs: string[]): string[] {
  return [...new Set(valeurs.filter(Boolean))].sort((a, b) => a.localeCompare(b, "fr"));
}

function insensible(a: string, b: string): boolean {
  return a.localeCompare(b, "fr", { sensitivity: "accent" }) === 0;
}

function contient(valeur: string, aiguille: string): boolean {
  return valeur.toLocaleLowerCase("fr").includes(aiguille.toLocaleLowerCase("fr"));
}

function anneeValide(valeur: string): boolean {
  return /^\d{4}$/.test(valeur);
}

function valeursDe(etat: EtatFiltres, cle: CleFiltre): string[] {
  return cle === "annee" ? etat.annees : etat[cle];
}

function avecValeurs(etat: EtatFiltres, cle: CleFiltre, valeurs: string[]): EtatFiltres {
  if (cle === "concours") return { ...etat, concours: valeurs };
  if (cle === "filiere") return { ...etat, filiere: valeurs };
  if (cle === "matiere") return { ...etat, matiere: valeurs };
  return { ...etat, annees: valeurs };
}

/** Options des zones de filtre, dérivées des épreuves réellement publiées. */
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
 * Année affichée quand une seule valeur est en jeu.
 * Sans année dans l'adresse, la plus récente du catalogue.
 * Une année déjà présente dans l'adresse est conservée, même si elle est illisible.
 */
export function anneeRetenue(demandee: string, annees: readonly number[]): string {
  if (demandee !== "") return demandee;
  return anneeLaPlusRecente(annees);
}

/**
 * Année envoyée à la liste du catalogue quand l'adresse n'en répète pas plusieurs.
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
  const concours = lireValeurs(sp, "concours");
  const filiere = lireValeurs(sp, "filiere");
  const matiere = lireValeurs(sp, "matiere");
  const annees = lireValeurs(sp, "annee");
  const annee = annees[0] ?? "";
  const q = lireValeurs(sp, "q")[0] ?? "";
  const corrige = lireValeurs(sp, "corrige")[0] === "1";
  const anneeInvalide = annees.length > 0 && annees.every((valeur) => !anneeValide(valeur));
  const api: Record<string, string | undefined> = {
    concours: concours.length === 1 ? concours[0] : undefined,
    filiere: filiere.length === 1 ? filiere[0] : undefined,
    matiere: matiere.length === 1 ? matiere[0] : undefined,
    annee: annees.length === 1 && anneeValide(annees[0]) ? annees[0] : undefined,
    q: q || undefined,
    corrige: corrige ? "1" : undefined,
  };
  return {
    api,
    concours,
    filiere,
    matiere,
    annee,
    annees,
    q,
    corrige,
    actifs: Boolean(concours.length || filiere.length || matiere.length || annees.length || q || corrige),
    anneeInvalide,
  };
}

export function etatDesFiltres(lecture: LectureFiltres): EtatFiltres {
  return {
    concours: lecture.concours,
    filiere: lecture.filiere,
    matiere: lecture.matiere,
    annees: lecture.annees,
    q: lecture.q,
    corrige: lecture.corrige,
  };
}

/** Vrai dès qu'une même clé porte plusieurs valeurs : la liste se filtre localement. */
export function plusieursValeurs(lecture: LectureFiltres): boolean {
  return (
    lecture.concours.length > 1 ||
    lecture.filiere.length > 1 ||
    lecture.matiere.length > 1 ||
    lecture.annees.length > 1
  );
}

/**
 * L'adresse répète chaque année publiée. C'est l'état « tout le catalogue »,
 * distinct de l'accueil sans paramètre `annee` (année la plus récente).
 */
function couvreToutesLesAnnees(
  demandees: readonly string[],
  publiees: readonly number[],
): boolean {
  if (publiees.length === 0 || demandees.length === 0) return false;
  const voulu = new Set(publiees.map(String));
  if (demandees.length !== voulu.size) return false;
  return demandees.every((annee) => voulu.has(annee));
}

export function estCatalogueEntier(
  etat: EtatFiltres,
  anneesPubliees: readonly number[],
): boolean {
  return (
    etat.concours.length === 0 &&
    etat.filiere.length === 0 &&
    etat.matiere.length === 0 &&
    etat.q === "" &&
    !etat.corrige &&
    couvreToutesLesAnnees(etat.annees, anneesPubliees)
  );
}

function comparerAnnee(a: string, b: string): number {
  const na = anneeValide(a) ? Number(a) : -1;
  const nb = anneeValide(b) ? Number(b) : -1;
  return nb - na || a.localeCompare(b, "fr");
}

/** Tags de la ligne. L'année par défaut, et le catalogue entier, n'en posent pas. */
export function tagsActifs(etat: EtatFiltres, anneesPubliees: readonly number[]): TagFiltre[] {
  const tags: TagFiltre[] = [];
  for (const cle of ["concours", "filiere", "matiere"] as const) {
    for (const valeur of etat[cle]) tags.push({ cle, valeur, libelle: valeur });
  }
  if (!couvreToutesLesAnnees(etat.annees, anneesPubliees)) {
    for (const valeur of [...etat.annees].sort(comparerAnnee)) {
      tags.push({ cle: "annee", valeur, libelle: valeur });
    }
  }
  if (etat.q) tags.push({ cle: "q", valeur: etat.q, libelle: `Recherche : ${etat.q}` });
  if (etat.corrige) tags.push({ cle: "corrige", valeur: "1", libelle: "Avec copie commentée" });
  return tags;
}

/** Retrait immédiat d'un tag, sans validation de panneau. */
export function retirerTag(etat: EtatFiltres, tag: Pick<TagFiltre, "cle" | "valeur">): EtatFiltres {
  if (tag.cle === "q") return { ...etat, q: "" };
  if (tag.cle === "corrige") return { ...etat, corrige: false };
  return avecValeurs(
    etat,
    tag.cle,
    valeursDe(etat, tag.cle).filter((valeur) => valeur !== tag.valeur),
  );
}

/**
 * Vide concours, filière, matière, recherche et corrigé, et répète chaque
 * année publiée. L'adresse nue reste, elle, l'année la plus récente.
 */
export function toutSupprimer(anneesPubliees: readonly number[]): EtatFiltres {
  return {
    concours: [],
    filiere: [],
    matiere: [],
    annees: anneesPubliees.map((annee) => String(annee)),
    q: "",
    corrige: false,
  };
}

/**
 * Cases cochées à l'ouverture du panneau.
 * Sans année dans l'adresse, seule la plus récente est cochée : elle décrit
 * la liste, et la valider ne pose pas de tag.
 */
export function casesDuPanneau(
  etat: EtatFiltres,
  cle: CleFiltre,
  anneesPubliees: readonly number[],
): string[] {
  if (cle !== "annee") return [...etat[cle]];
  if (etat.annees.length === 0) {
    const recente = anneeLaPlusRecente(anneesPubliees);
    return recente ? [recente] : [];
  }
  return [...etat.annees];
}

/**
 * Valide le panneau. Aucune case : on retire les tags de ce filtre.
 * Pour l'année, cela revient au défaut (la plus récente, sans tag),
 * y compris si la seule case cochée est cette année-là.
 */
export function validerPanneau(
  etat: EtatFiltres,
  cle: CleFiltre,
  cochees: readonly string[],
  anneesPubliees: readonly number[],
): EtatFiltres {
  const valeurs = uniques(cochees);
  if (cle === "annee" && valeurs.length === 1 && valeurs[0] === anneeLaPlusRecente(anneesPubliees)) {
    return { ...etat, annees: [] };
  }
  return avecValeurs(etat, cle, valeurs);
}

/** Query string sans clé nouvelle. Une valeur répétée répète la clé. */
export function serialiserFiltres(etat: EtatFiltres): string {
  const params = new URLSearchParams();
  for (const cle of CLES_FILTRE) {
    for (const valeur of valeursDe(etat, cle)) params.append(cle, valeur);
  }
  if (etat.q) params.append("q", etat.q);
  if (etat.corrige) params.append("corrige", "1");
  return params.toString();
}

export function hrefFiltres(etat: EtatFiltres): string {
  const serie = serialiserFiltres(etat);
  return serie ? `/?${serie}` : "/";
}

function respecte(valeur: string, demandees: readonly string[], mode: "exact" | "contient"): boolean {
  if (demandees.length === 0) return true;
  return demandees.some((demande) =>
    mode === "exact" ? insensible(valeur, demande) : contient(valeur, demande),
  );
}

function correspondRecherche(ep: EpreuveList, q: string): boolean {
  if (contient(ep.matiere, q) || contient(ep.concours, q)) return true;
  return /^\d+$/.test(q) && ep.annee === Number(q);
}

/**
 * Années qui restreignent la liste.
 * `null` : toutes les années publiées (pas de contrainte).
 */
function contrainteAnnee(
  demandees: readonly string[],
  publiees: readonly number[],
): readonly string[] | null {
  if (couvreToutesLesAnnees(demandees, publiees)) return null;
  if (demandees.length === 0) {
    const recente = anneeLaPlusRecente(publiees);
    return recente ? [recente] : [];
  }
  return demandees;
}

/**
 * Intersection entre filtres, union à l'intérieur d'un filtre.
 * Sert quand une clé est répétée : l'API n'accepte qu'une valeur.
 */
export function filtrerCatalogue(
  epreuves: readonly EpreuveList[],
  etat: EtatFiltres,
  anneesPubliees: readonly number[],
): EpreuveList[] {
  if (etat.annees.length > 0 && etat.annees.every((annee) => !anneeValide(annee))) return [];
  const annees = contrainteAnnee(etat.annees, anneesPubliees);
  return epreuves.filter((ep) => {
    if (annees && !annees.includes(String(ep.annee))) return false;
    if (!respecte(ep.concours, etat.concours, "exact")) return false;
    if (!respecte(ep.filiere, etat.filiere, "exact")) return false;
    if (!respecte(ep.matiere, etat.matiere, "contient")) return false;
    if (etat.corrige && !ep.has_corrige) return false;
    if (etat.q && !correspondRecherche(ep, etat.q)) return false;
    return true;
  });
}
