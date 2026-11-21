import {
  banquesAffichees,
  banquesDeFamille,
  familleBanque,
  lireFamille,
  libelleBanque,
  type Famille,
} from "./banques.ts";
import { filieresAffichees, libelleFiliere } from "./filieres.ts";
import { libelleMatiere } from "./libelleMatiere.ts";
import type { EpreuveList } from "./types";

/** Session courante, utilisée pour signaler les rapports à paraître. */
export const ANNEE_DEFAUT = "2026";

/** Le catalogue vit sur `/epreuves` ; l'accueil est la page d'arrivée. */
export const CHEMIN_CATALOGUE = "/epreuves";

export type OptionsFiltres = {
  concours: string[];
  filieres: string[];
  matieres: string[];
  annees: number[];
  /** Vrai si au moins une épreuve du catalogue a un corrigé publié. */
  avecCorrige: boolean;
};

export type CleFiltre = "concours" | "filiere" | "matiere" | "annee";
export const comparerLibellesFiltres = new Intl.Collator("fr", { sensitivity: "base", numeric: true }).compare;
export const FORMATS_CORRIGE = ["brut", "guide"] as const;
export type FormatCorrige = (typeof FORMATS_CORRIGE)[number];
export const LIBELLES_FORMAT_CORRIGE = { brut: "Corrigé brut", guide: "Corrigé guidé" } as const;

type FiltresDocuments = {
  corrige: boolean;
  sujet?: true;
  rapport?: true;
  formatsCorrige?: FormatCorrige[];
};

/**
 * État d'adresse des filtres. Une liste vide n'ajoute pas de contrainte.
 */
export type EtatFiltres = FiltresDocuments & {
  /** Variante de présentation. Absente : liste. */
  affichage?: "galerie";
  /** Famille de concours (`famille=`). Absente : tous les concours. */
  famille?: Famille;
  concours: string[];
  filiere: string[];
  matiere: string[];
  /** Vide : toutes les sessions. */
  annees: string[];
  q: string;
};

export type TagFiltre = {
  cle: CleFiltre | "q" | "corrige" | "sujet" | "rapport" | "format_corrige";
  valeur: string;
  libelle: string;
};

export type LectureFiltres = FiltresDocuments & {
  affichage?: EtatFiltres["affichage"];
  famille?: Famille;
  concours: string[];
  filiere: string[];
  matiere: string[];
  annee: string;
  annees: string[];
  q: string;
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

/** Slug stable d'URL : segments non vides, sans capitale. */
const SLUG_MATIERE = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

function representantMatiere(valeurs: readonly string[]): string {
  const distinctes = [...new Set(valeurs)];
  const slugs = distinctes
    .filter((valeur) => SLUG_MATIERE.test(valeur))
    .sort((a, b) => a.localeCompare(b, "fr"));
  const ecrit = [...distinctes].sort((a, b) => a.localeCompare(b, "fr"));
  return slugs[0] ?? ecrit[0] ?? "";
}

/**
 * Une entrée de menu par libellé normalisé.
 * « Maths A » et « maths-a » n'en font qu'une ; l'adresse garde le slug.
 */
export function matieresAffichees(matieres: readonly string[]): string[] {
  const groupes = new Map<string, string[]>();
  for (const brut of matieres) {
    const valeur = brut.trim();
    if (!valeur) continue;
    const cle = normaliserFiltreListe(libelleMatiere(valeur));
    const liste = groupes.get(cle);
    if (liste) liste.push(valeur);
    else groupes.set(cle, [valeur]);
  }
  return [...groupes.values()]
    .map((valeurs) => representantMatiere(valeurs))
    .sort((a, b) => libelleMatiere(a).localeCompare(libelleMatiere(b), "fr"));
}

/**
 * Ramène une matière d'adresse sur le slug publié du même libellé.
 * Sans équivalent publié, la valeur d'origine reste.
 */
export function alignerMatieres(
  demandees: readonly string[],
  publiees: readonly string[],
): string[] {
  const vus = new Set<string>();
  const sortie: string[] = [];
  for (const demande of demandees) {
    const cle = normaliserFiltreListe(libelleMatiere(demande));
    const canonique =
      publiees.find((publiee) => normaliserFiltreListe(libelleMatiere(publiee)) === cle) ?? demande;
    if (vus.has(canonique)) continue;
    vus.add(canonique);
    sortie.push(canonique);
  }
  return sortie;
}

/**
 * Libellé d'une case de menu. L'identifiant stocké dans l'adresse ne change pas.
 * Concours et filière réutilisent leurs tables ; la matière, `libelleMatiere`.
 */
export function libelleOptionFiltre(cle: CleFiltre, valeur: string): string {
  if (cle === "concours") return libelleBanque(valeur);
  if (cle === "filiere") return libelleFiliere(valeur);
  if (cle === "matiere") return libelleMatiere(valeur);
  return valeur;
}

/**
 * Forme comparable du champ « Filtrer la liste… ».
 * NFD sépare les accents, qui sont ensuite retirés ; la casse est ignorée.
 */
export function normaliserFiltreListe(valeur: string): string {
  return valeur.normalize("NFD").replace(/\p{M}/gu, "").toLocaleLowerCase("fr");
}

/** Vrai si la requête est contenue dans le libellé ou dans l'identifiant. */
export function correspondFiltreListe(libelle: string, identifiant: string, requete: string): boolean {
  const aiguille = normaliserFiltreListe(requete.trim());
  if (!aiguille) return true;
  const forme = normaliserFiltreListe(libelle);
  const cle = normaliserFiltreListe(identifiant);
  return forme.includes(aiguille) || cle.includes(aiguille);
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
export function optionsFiltres(epreuves: readonly EpreuveList[]): OptionsFiltres {
  return {
    concours: banquesAffichees(epreuves.map((ep) => ep.concours)),
    filieres: filieresAffichees(epreuves.map((ep) => ep.filiere)),
    matieres: matieresAffichees(epreuves.map((ep) => ep.matiere)),
    annees: [...new Set(epreuves.map((ep) => ep.annee))].sort((a, b) => b - a),
    avecCorrige: epreuves.some((ep) => ep.has_corrige),
  };
}

export type FacettesBrutes = {
  concours: string[];
  filieres: string[];
  matieres: string[];
  annees: number[];
  avec_corrige: boolean;
};

export function optionsDepuisFacettes(brut: FacettesBrutes): OptionsFiltres {
  return {
    concours: banquesAffichees(brut.concours),
    filieres: filieresAffichees(brut.filieres),
    matieres: matieresAffichees(brut.matieres),
    annees: [...new Set(brut.annees)].sort((a, b) => b - a),
    avecCorrige: brut.avec_corrige,
  };
}

/**
 * Banques envoyées à l'API. Sans famille : celles de l'adresse. Avec une
 * famille : celles de l'adresse qui en font partie, ou toutes les siennes.
 * Liste vide avec une famille : aucune banque ne convient.
 */
export function concoursEffectifs(etat: Pick<EtatFiltres, "famille" | "concours">): string[] {
  if (!etat.famille) return [...etat.concours];
  const famille = etat.famille;
  if (etat.concours.length === 0) return banquesDeFamille(famille);
  return etat.concours.filter((valeur) => familleBanque(valeur) === famille);
}

/** Restreint le menu Concours à la famille choisie. */
export function optionsPourFamille(options: OptionsFiltres, famille: Famille | undefined): OptionsFiltres {
  if (!famille) return options;
  return { ...options, concours: options.concours.filter((valeur) => familleBanque(valeur) === famille) };
}

/**
 * Changer de catégorie retire les sélections de concours, filière et matière.
 */
export function etatFamille(etat: EtatFiltres, famille: Famille | undefined): EtatFiltres {
  const suivant: EtatFiltres = { ...etat, concours: [], filiere: [], matiere: [] };
  if (famille) suivant.famille = famille;
  else delete suivant.famille;
  return suivant;
}

/**
 * Badge d'une banque (deuxième niveau, sous les familles) : un lien qui ne
 * garde que cette banque, ou qui la retire si c'est déjà la seule choisie.
 * Filière et matière repartent de zéro.
 */
export function etatBanque(etat: EtatFiltres, concours: string): EtatFiltres {
  const seule = banqueSeule(etat);
  const cible = libelleBanque(concours);
  return { ...etat, concours: seule === cible ? [] : [concours], filiere: [], matiere: [] };
}

/** Libellé de la banque choisie si l'adresse n'en porte qu'une, sinon `null`. */
export function banqueSeule(etat: Pick<EtatFiltres, "concours">): string | null {
  const libelles = new Set(etat.concours.map((valeur) => libelleBanque(valeur)));
  return libelles.size === 1 ? [...libelles][0] ?? null : null;
}

/** Lit la query string de l'accueil. Seul `corrige=1` active le filtre corrigé. */
export function lireFiltres(
  sp: Record<string, string | string[] | undefined>,
): LectureFiltres {
  const famille = lireFamille(lireValeurs(sp, "famille")[0]);
  const concours = lireValeurs(sp, "concours");
  const filiere = lireValeurs(sp, "filiere");
  const matiere = lireValeurs(sp, "matiere");
  const annees = lireValeurs(sp, "annee");
  const annee = annees[0] ?? "";
  const q = lireValeurs(sp, "q")[0] ?? "";
  const formatsCorrige = lireValeurs(sp, "format_corrige").filter(
    (valeur): valeur is FormatCorrige => valeur === "brut" || valeur === "guide",
  );
  const corrige = lireValeurs(sp, "corrige")[0] === "1" || formatsCorrige.length > 0;
  const sujet = lireValeurs(sp, "sujet")[0] === "1";
  const rapport = lireValeurs(sp, "rapport")[0] === "1";
  const anneeInvalide = annees.length > 0 && annees.every((valeur) => !anneeValide(valeur));
  return {
    ...(lireValeurs(sp, "affichage")[0] === "galerie" ? { affichage: "galerie" as const } : {}),
    ...(famille ? { famille } : {}),
    concours,
    filiere,
    matiere,
    annee,
    annees,
    q,
    corrige,
    ...(formatsCorrige.length ? { formatsCorrige } : {}),
    ...(sujet ? { sujet: true as const } : {}),
    ...(rapport ? { rapport: true as const } : {}),
    actifs: Boolean(
      famille || concours.length || filiere.length || matiere.length || annees.length || q || corrige || sujet || rapport,
    ),
    anneeInvalide,
  };
}

export function etatDesFiltres(lecture: LectureFiltres): EtatFiltres {
  return {
    ...(lecture.affichage ? { affichage: lecture.affichage } : {}),
    ...(lecture.famille ? { famille: lecture.famille } : {}),
    concours: lecture.concours,
    filiere: lecture.filiere,
    matiere: lecture.matiere,
    annees: lecture.annees,
    q: lecture.q,
    corrige: lecture.corrige,
    ...(lecture.formatsCorrige?.length ? { formatsCorrige: lecture.formatsCorrige } : {}),
    ...(lecture.sujet ? { sujet: true as const } : {}),
    ...(lecture.rapport ? { rapport: true as const } : {}),
  };
}

/**
 * L'adresse répète chaque année publiée. Même ensemble que l'annuaire
 * sans paramètre `annee` : pas de tag, pas de réduction.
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
    !etat.famille &&
    etat.concours.length === 0 &&
    etat.filiere.length === 0 &&
    etat.matiere.length === 0 &&
    etat.q === "" &&
    !etat.corrige && !etat.sujet && !etat.rapport && !etat.formatsCorrige?.length &&
    (etat.annees.length === 0 || couvreToutesLesAnnees(etat.annees, anneesPubliees))
  );
}

function comparerAnnee(a: string, b: string): number {
  const na = anneeValide(a) ? Number(a) : -1;
  const nb = anneeValide(b) ? Number(b) : -1;
  return nb - na || a.localeCompare(b, "fr");
}

/** Filtres explicites représentés dans la barre de résultats. */
export function tagsActifs(etat: EtatFiltres, anneesPubliees: readonly number[]): TagFiltre[] {
  const tags: TagFiltre[] = [];
  const banquesVues = new Set<string>();
  for (const valeur of etat.concours) {
    const libelle = libelleBanque(valeur);
    if (banquesVues.has(libelle)) continue;
    banquesVues.add(libelle);
    tags.push({ cle: "concours", valeur, libelle });
  }
  const filieresVues = new Set<string>();
  for (const valeur of etat.filiere) {
    const libelle = libelleFiliere(valeur);
    if (filieresVues.has(libelle)) continue;
    filieresVues.add(libelle);
    tags.push({ cle: "filiere", valeur, libelle });
  }
  const matieresVues = new Set<string>();
  for (const valeur of etat.matiere) {
    const cle = normaliserFiltreListe(libelleMatiere(valeur));
    if (matieresVues.has(cle)) continue;
    matieresVues.add(cle);
    tags.push({ cle: "matiere", valeur, libelle: libelleMatiere(valeur) });
  }
  if (!couvreToutesLesAnnees(etat.annees, anneesPubliees)) {
    for (const valeur of [...etat.annees].sort(comparerAnnee)) {
      tags.push({ cle: "annee", valeur, libelle: valeur });
    }
  }
  if (etat.q) tags.push({ cle: "q", valeur: etat.q, libelle: `Recherche : ${etat.q}` });
  if (etat.sujet) tags.push({ cle: "sujet", valeur: "1", libelle: "Avec sujet" });
  if (etat.rapport) tags.push({ cle: "rapport", valeur: "1", libelle: "Avec rapport du jury" });
  if (etat.corrige && !etat.formatsCorrige?.length) {
    tags.push({ cle: "corrige", valeur: "1", libelle: "Avec corrigé" });
  }
  for (const format of etat.formatsCorrige ?? []) {
    tags.push({ cle: "format_corrige", valeur: format, libelle: LIBELLES_FORMAT_CORRIGE[format] });
  }
  return tags;
}

/** Retrait immédiat d'un tag, sans validation de panneau. */
export function retirerTag(etat: EtatFiltres, tag: Pick<TagFiltre, "cle" | "valeur">): EtatFiltres {
  if (tag.cle === "q") return { ...etat, q: "" };
  if (tag.cle === "corrige") return { ...etat, corrige: false, formatsCorrige: undefined };
  if (tag.cle === "sujet" || tag.cle === "rapport") return { ...etat, [tag.cle]: undefined };
  if (tag.cle === "format_corrige") {
    return { ...etat, formatsCorrige: etat.formatsCorrige?.filter((format) => format !== tag.valeur) };
  }
  if (tag.cle === "concours") {
    const libelle = libelleBanque(tag.valeur);
    return validerPanneau(etat, "concours", etat.concours.filter((valeur) => libelleBanque(valeur) !== libelle));
  }
  if (tag.cle === "filiere") {
    const libelle = libelleFiliere(tag.valeur);
    return validerPanneau(etat, "filiere", etat.filiere.filter((valeur) => libelleFiliere(valeur) !== libelle));
  }
  if (tag.cle === "matiere") {
    const cle = normaliserFiltreListe(libelleMatiere(tag.valeur));
    return {
      ...etat,
      matiere: etat.matiere.filter(
        (valeur) => normaliserFiltreListe(libelleMatiere(valeur)) !== cle,
      ),
    };
  }
  return avecValeurs(
    etat,
    tag.cle,
    valeursDe(etat, tag.cle).filter((valeur) => valeur !== tag.valeur),
  );
}

/**
 * Vide concours, filière, matière, recherche, corrigé et année.
 * L'adresse nue affiche toutes les sessions.
 */
export function toutSupprimer(): EtatFiltres {
  return {
    concours: [],
    filiere: [],
    matiere: [],
    annees: [],
    q: "",
    corrige: false,
  };
}

/** Remet les filtres à zéro en gardant la recherche et le mode de présentation. */
export function effacerFiltres(etat: EtatFiltres): EtatFiltres {
  return { ...toutSupprimer(), q: etat.q, ...(etat.affichage ? { affichage: etat.affichage } : {}) };
}

/** Les choix en aval sont réinitialisés quand leur liste change. */
export function validerPanneau(
  etat: EtatFiltres,
  cle: CleFiltre,
  cochees: readonly string[],
): EtatFiltres {
  const valeurs = uniques(cochees);
  if (cle === "concours" && banquesAffichees(etat.concours).join("|") !== banquesAffichees(valeurs).join("|")) {
    return { ...etat, concours: valeurs, filiere: [], matiere: [] };
  }
  if (cle === "filiere") return { ...etat, filiere: valeurs, matiere: [] };
  return avecValeurs(etat, cle, valeurs);
}

function ajouterDocuments(params: URLSearchParams, etat: EtatFiltres) {
  if (etat.sujet) params.append("sujet", "1");
  if (etat.rapport) params.append("rapport", "1");
  if (etat.corrige) params.append("corrige", "1");
  for (const format of etat.formatsCorrige ?? []) params.append("format_corrige", format);
}

/** Paramètres de la page. Une valeur répétée répète la clé. */
export function serialiserFiltres(etat: EtatFiltres): string {
  const params = new URLSearchParams();
  if (etat.famille) params.append("famille", etat.famille);
  for (const cle of CLES_FILTRE) {
    for (const valeur of valeursDe(etat, cle)) params.append(cle, valeur);
  }
  if (etat.q) params.append("q", etat.q);
  ajouterDocuments(params, etat);
  if (etat.affichage) params.append("affichage", etat.affichage);
  return params.toString();
}

export function hrefFiltres(etat: EtatFiltres): string {
  const serie = serialiserFiltres(etat);
  return serie ? `${CHEMIN_CATALOGUE}?${serie}` : CHEMIN_CATALOGUE;
}

const CLES_ANCIEN_ACCUEIL = [
  "famille",
  "concours",
  "filiere",
  "matiere",
  "annee",
  "q",
  "corrige",
  "page",
] as const;

/**
 * Ancienne adresse du catalogue (`/?q=…`). `null` si l'accueil n'a rien à
 * transférer : les autres paramètres (campagne, etc.) restent sur `/`.
 */
export function cibleAncienCatalogue(
  sp: Record<string, string | string[] | undefined>,
): string | null {
  const params = new URLSearchParams();
  for (const cle of CLES_ANCIEN_ACCUEIL) {
    const brut = sp[cle];
    if (brut === undefined) continue;
    for (const valeur of Array.isArray(brut) ? brut : [brut]) {
      if (valeur !== "") params.append(cle, valeur);
    }
  }
  const serie = params.toString();
  return serie ? `${CHEMIN_CATALOGUE}?${serie}` : null;
}

export function parametresCatalogue(etat: EtatFiltres, page: number): URLSearchParams | null {
  if (etat.annees.length > 0 && etat.annees.every((annee) => !anneeValide(annee))) return null;
  const concours = concoursEffectifs(etat);
  if (etat.famille && concours.length === 0) return null;
  const params = new URLSearchParams();
  for (const valeur of concours) params.append("concours", valeur);
  for (const valeur of etat.filiere) params.append("filiere", valeur);
  for (const valeur of etat.matiere) params.append("matiere", valeur);
  for (const annee of etat.annees.filter(anneeValide)) params.append("annee", annee);
  if (etat.q) params.append("q", etat.q);
  ajouterDocuments(params, etat);
  if (page > 1) params.append("page", String(page));
  return params;
}

export function parametresFacettes(concours: readonly string[], filiere: readonly string[]): URLSearchParams {
  const params = new URLSearchParams();
  for (const valeur of concours) params.append("concours", valeur);
  for (const valeur of filiere) params.append("filiere", valeur);
  return params;
}

export function hrefPage(etat: EtatFiltres, page: number): string {
  const base = hrefFiltres(etat);
  if (page <= 1) return base;
  return `${base}${base.includes("?") ? "&" : "?"}page=${page}`;
}

export function idsPlans(count: number, taille: number): { id: number }[] {
  if (taille < 1 || count <= 0) return [];
  const pages = Math.ceil(count / taille);
  return Array.from({ length: pages }, (_, id) => ({ id }));
}
