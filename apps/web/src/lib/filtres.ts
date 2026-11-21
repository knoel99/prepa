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

/**
 * Année du catalogue quand l'adresse n'en donne pas, tant qu'aucune famille ni
 * banque n'est choisie (`anneeParDefautActive`). Avec une famille ou une banque,
 * pas d'année d'office : la liste, triée par année décroissante, ouvre sur la
 * dernière session de la sélection, même si elle n'est pas 2026.
 */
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

/**
 * État d'adresse des filtres. Une liste vide n'ajoute pas de contrainte, sauf
 * l'année : vide veut dire 2026 quand ni famille ni banque n'est choisie.
 */
export type EtatFiltres = {
  /** Variante de présentation. Absente : liste. */
  affichage?: "galerie";
  /** Famille de concours (`famille=`). Absente : tous les concours. */
  famille?: Famille;
  concours: string[];
  filiere: string[];
  matiere: string[];
  /** Années explicites. Vide : l'année 2026, sans tag. */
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
  affichage?: EtatFiltres["affichage"];
  famille?: Famille;
  concours: string[];
  filiere: string[];
  matiere: string[];
  /**
   * Première année lue, ou chaîne vide.
   * Vide : l'accueil retient 2026 (`anneeRetenue`).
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
 * Année écrite dans l'adresse.
 * Sans année, 2026. Une année déjà présente est conservée, même si elle est illisible.
 */
export function anneeRetenue(demandee: string): string {
  return demandee === "" ? ANNEE_DEFAUT : demandee;
}

/**
 * Année envoyée à une liste quand l'adresse n'en répète pas plusieurs.
 * Sans année, 2026. Une année illisible ne devient pas ce défaut.
 */
export function anneePourListe(anneeUrl: string, anneeInvalide: boolean): string | undefined {
  if (anneeInvalide) return undefined;
  return anneeRetenue(anneeUrl);
}

/** Vrai pour l'accueil : aucune année, ou seulement 2026. */
export function anneeEstDefaut(annees: readonly string[]): boolean {
  return annees.length === 0 || (annees.length === 1 && annees[0] === ANNEE_DEFAUT);
}

/**
 * 2026 ne s'applique d'office que sans famille ni banque. Une banque sans
 * session 2026 (BCE 2025, par exemple) ne disparaît donc pas quand on la choisit.
 */
export function anneeParDefautActive(etat: Pick<EtatFiltres, "famille" | "concours">): boolean {
  return !etat.famille && etat.concours.length === 0;
}

/** Vrai si la liste est réduite à 2026 sans que l'adresse l'écrive autrement. */
export function anneeImplicite(etat: EtatFiltres): boolean {
  return anneeParDefautActive(etat) && anneeEstDefaut(etat.annees);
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
 * Lien d'une famille (ou de « Tous les concours »). Banque, matière et années
 * et filière repartent de zéro ; recherche et corrigé restent.
 */
export function etatFamille(etat: EtatFiltres, famille: Famille | undefined): EtatFiltres {
  const suivant: EtatFiltres = { ...etat, concours: [], filiere: [], matiere: [], annees: [] };
  if (famille) suivant.famille = famille;
  else delete suivant.famille;
  return suivant;
}

/**
 * Badge d'une banque (deuxième niveau, sous les familles) : un lien qui ne
 * garde que cette banque, ou qui la retire si c'est déjà la seule choisie.
 * Famille, recherche et corrigé restent ; filière, matière et années repartent
 * de zéro (elles dépendent de la banque).
 */
export function etatBanque(etat: EtatFiltres, concours: string): EtatFiltres {
  const seule = banqueSeule(etat);
  const cible = libelleBanque(concours);
  return { ...etat, concours: seule === cible ? [] : [concours], filiere: [], matiere: [], annees: [] };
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
  const corrige = lireValeurs(sp, "corrige")[0] === "1";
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
    actifs: Boolean(
      famille || concours.length || filiere.length || matiere.length || annees.length || q || corrige,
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
    !etat.corrige &&
    couvreToutesLesAnnees(etat.annees, anneesPubliees)
  );
}

/** Accueil : aucun autre filtre, et l'année 2026 (implicite ou écrite). */
export function estVueDefaut(etat: EtatFiltres): boolean {
  return (
    etat.filiere.length === 0 &&
    etat.matiere.length === 0 &&
    etat.q === "" &&
    !etat.corrige &&
    anneeImplicite(etat)
  );
}

function comparerAnnee(a: string, b: string): number {
  const na = anneeValide(a) ? Number(a) : -1;
  const nb = anneeValide(b) ? Number(b) : -1;
  return nb - na || a.localeCompare(b, "fr");
}

/** Tags de la ligne. L'année 2026, et le catalogue entier, n'en posent pas. */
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
  if (!anneeImplicite(etat) && !couvreToutesLesAnnees(etat.annees, anneesPubliees)) {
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
  if (tag.cle === "concours") {
    const libelle = libelleBanque(tag.valeur);
    return {
      ...etat,
      concours: etat.concours.filter((valeur) => libelleBanque(valeur) !== libelle),
    };
  }
  if (tag.cle === "filiere") {
    const libelle = libelleFiliere(tag.valeur);
    return {
      ...etat,
      filiere: etat.filiere.filter((valeur) => libelleFiliere(valeur) !== libelle),
    };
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
 * L'adresse nue ouvre 2026.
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

/**
 * « Effacer » de la barre : vide les pastilles et le corrigé, garde la recherche
 * et la famille (premier niveau, hors pastilles : « Tous les concours » la retire).
 */
export function effacerFiltres(etat: EtatFiltres): EtatFiltres {
  return { ...etat, ...toutSupprimer(), q: etat.q };
}

/** Nombre de valeurs actives d'une pastille, tel que l'affichent les tags. */
export function compteFiltre(tags: readonly TagFiltre[], cle: CleFiltre): number {
  return tags.filter((tag) => tag.cle === cle).length;
}

/**
 * Compteur affiché sur une pastille. L'année 2026 retenue par défaut est un
 * vrai filtre (la liste ne montre qu'elle) : la pastille Année la signale,
 * même sans tag ni paramètre d'adresse.
 */
export function compteAffiche(
  tags: readonly TagFiltre[],
  etat: EtatFiltres,
  cle: CleFiltre,
): number {
  const compte = compteFiltre(tags, cle);
  if (cle === "annee" && compte === 0 && anneeImplicite(etat)) return 1;
  return compte;
}

/**
 * Cases cochées à l'ouverture du panneau.
 * Sans année, ou avec seulement 2026, seule 2026 est cochée.
 * Toutes les années publiées écrites dans l'adresse restent cochées :
 * les valider ne pose pas de tag et ouvre l'annuaire entier.
 */
export function casesDuPanneau(
  etat: EtatFiltres,
  cle: CleFiltre,
  anneesPubliees: readonly number[],
): string[] {
  if (cle !== "annee") return [...etat[cle]];
  if (anneeImplicite(etat)) return [ANNEE_DEFAUT];
  if (couvreToutesLesAnnees(etat.annees, anneesPubliees)) {
    return anneesPubliees.map((annee) => String(annee));
  }
  return [...etat.annees];
}

/**
 * Valide le panneau. Aucune case : on retire les tags de ce filtre.
 * Pour l'année, aucune case ou seulement 2026 reviennent à l'accueil.
 * Toutes les années publiées restent écrites : c'est l'annuaire entier.
 * Une sélection plus étroite réduit la liste.
 */
export function validerPanneau(
  etat: EtatFiltres,
  cle: CleFiltre,
  cochees: readonly string[],
  anneesPubliees: readonly number[],
): EtatFiltres {
  const valeurs = uniques(cochees);
  if (cle === "concours") {
    const avant = banquesAffichees(etat.concours);
    const apres = banquesAffichees(valeurs);
    if (avant.join("|") !== apres.join("|")) {
      return { ...etat, concours: valeurs, filiere: [], matiere: [], annees: [] };
    }
  }
  if (
    cle === "annee" &&
    (valeurs.length === 0 ||
      (anneeParDefautActive(etat) && valeurs.length === 1 && valeurs[0] === ANNEE_DEFAUT))
  ) {
    return { ...etat, annees: [] };
  }
  if (cle === "annee" && couvreToutesLesAnnees(valeurs, anneesPubliees)) {
    return { ...etat, annees: anneesPubliees.map((annee) => String(annee)) };
  }
  return avecValeurs(etat, cle, valeurs);
}

/** Paramètres de la page. Une valeur répétée répète la clé. */
export function serialiserFiltres(etat: EtatFiltres): string {
  const params = new URLSearchParams();
  if (etat.famille) params.append("famille", etat.famille);
  for (const cle of CLES_FILTRE) {
    for (const valeur of valeursDe(etat, cle)) params.append(cle, valeur);
  }
  if (etat.q) params.append("q", etat.q);
  if (etat.corrige) params.append("corrige", "1");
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
  const annees =
    etat.annees.length === 0
      ? anneeParDefautActive(etat)
        ? [ANNEE_DEFAUT]
        : []
      : etat.annees.filter(anneeValide);
  for (const annee of annees) params.append("annee", annee);
  if (etat.q) params.append("q", etat.q);
  if (etat.corrige) params.append("corrige", "1");
  if (page > 1) params.append("page", String(page));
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
