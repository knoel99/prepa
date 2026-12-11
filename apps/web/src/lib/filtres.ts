/**
 * État des filtres du catalogue dans l'adresse (`/epreuves?famille=…&concours=…`) :
 * lecture, écriture, filtres actifs. Le filtrage lui-même est dans `recherche.ts`.
 */
import { familleBanque, libelleBanque, libelleFamille, lireFamille, type Famille } from "./banques.ts";
import { libelleDiscipline, libelleOption, normaliser, type Facettes, type OptionFacette } from "./recherche.ts";

/** Le catalogue vit sur `/epreuves` ; l'accueil est la page d'arrivée. */
export const CHEMIN_CATALOGUE = "/epreuves";

export type CleFiltre = "concours" | "filiere" | "discipline" | "matiere" | "annee";
export const comparerLibellesFiltres = new Intl.Collator("fr", { sensitivity: "base", numeric: true }).compare;
export const FORMATS_CORRIGE = ["brut", "guide"] as const;
export type FormatCorrige = (typeof FORMATS_CORRIGE)[number];
export const LIBELLES_FORMAT_CORRIGE = { brut: "Corrigé brut", guide: "Corrigé guidé" } as const;

/** Ordre des résultats (`sort=`) ; absent : les plus récentes. */
export const TRIS = [
  { id: "recentes", libelle: "Plus récentes" },
  { id: "anciennes", libelle: "Plus anciennes" },
  { id: "concours", libelle: "Concours (A → Z)" },
] as const;
export type Tri = (typeof TRIS)[number]["id"];

/** État d'adresse des filtres. Une liste vide n'ajoute pas de contrainte. */
export type EtatFiltres = {
  /** Présentation : grille de cartes (absente), liste compacte (`liste`) ou une tuile par session (`sessions`). */
  affichage?: Affichage;
  /** Ordre (`sort=`). Absent : `recentes`. */
  tri?: Exclude<Tri, "recentes">;
  /** Famille de concours (`famille=`). Absente : tous les concours. */
  famille?: Famille;
  concours: string[];
  filiere: string[];
  /** Grande matière (`DISCIPLINES` de `recherche.ts`, `discipline=maths`). */
  discipline?: string[];
  matiere: string[];
  /** Vide : toutes les sessions. */
  annees: string[];
  q: string;
  corrige: boolean;
  sujet?: true;
  rapport?: true;
  formatsCorrige?: FormatCorrige[];
};

/** Présentations des résultats autres que la grille par défaut. */
export type Affichage = "liste" | "sessions";

/** Choix « Affichage », dans l'ordre : grille (adresse nue), liste compacte, sessions. */
export const AFFICHAGES = [
  { valeur: undefined, libelle: "Grille" },
  { valeur: "liste", libelle: "Liste" },
  { valeur: "sessions", libelle: "Sessions" },
] as const satisfies readonly { valeur: Affichage | undefined; libelle: string }[];

/** Rubriques du panneau des filtres ; chacune a son bouton (sauf « Épreuve », dans le panneau seulement). */
export type RubriqueFiltre = CleFiltre | "famille" | "documents";

export type TagFiltre = {
  cle: CleFiltre | "q" | "corrige" | "sujet" | "rapport" | "format_corrige";
  valeur: string;
  libelle: string;
};

type Parametres = Record<string, string | string[] | undefined>;

function uniques(valeurs: readonly string[]): string[] {
  // « --- » ne contient ni lettre ni chiffre : il ne filtrerait rien mais s'afficherait.
  return [...new Set(valeurs.map((v) => v.trim()).filter((v) => normaliser(v) !== ""))];
}

function lireValeurs(sp: Parametres, cle: string): string[] {
  const brut = sp[cle];
  return uniques(Array.isArray(brut) ? brut : brut ? [brut] : []);
}

/** `URLSearchParams` (route Next) vers la forme des `searchParams` d'une page. */
export function parametresEnObjet(params: URLSearchParams): Parametres {
  const sortie: Record<string, string[]> = {};
  for (const [cle, valeur] of params) (sortie[cle] ??= []).push(valeur);
  return sortie;
}

/** Forme comparable du champ « Chercher dans la liste… » (accents et casse ignorés). */
export function correspondFiltreListe(libelle: string, identifiant: string, requete: string): boolean {
  const aiguille = normaliser(requete);
  if (!aiguille) return true;
  return normaliser(libelle).includes(aiguille) || normaliser(identifiant).includes(aiguille);
}

type ChoixFiltre = Pick<OptionFacette, "valeur" | "libelle"> & { nombre?: number };

/** Choix du panneau, y compris les valeurs cochées qui ne sont plus dans les facettes. */
export function choixPanneau(
  rubrique: CleFiltre,
  options: readonly OptionFacette[],
  cochees: readonly string[],
): ChoixFiltre[] {
  const parValeur = new Map<string, ChoixFiltre>(options.map((option) => [option.valeur, option]));
  const valeurs = new Set([...cochees, ...parValeur.keys()]);
  return [...valeurs].map((valeur) => parValeur.get(valeur) ?? { valeur, libelle: valeur }).sort((a, b) => {
    if (rubrique === "annee") return comparerLibellesFiltres(b.valeur, a.valeur);
    // « Autres épreuves » ferme la liste des matières.
    const rang = rubrique === "discipline" ? Number(a.valeur === "autres") - Number(b.valeur === "autres") : 0;
    return rang || comparerLibellesFiltres(a.libelle, b.libelle);
  });
}

/** `affichage=liste`, `affichage=sessions`, et l'ancienne valeur `galerie` qui désigne la vue Sessions. */
export function lireAffichage(valeur: string | undefined): Affichage | undefined {
  if (valeur === "liste") return "liste";
  return valeur === "sessions" || valeur === "galerie" ? "sessions" : undefined;
}

/** Identifiants de discipline reconnus ; un inconnu ne filtrerait rien. */
function disciplinesConnues(valeurs: readonly string[]): string[] {
  return valeurs.filter((v) => libelleDiscipline(v) !== undefined);
}

/** Lit la query string du catalogue. Seul `corrige=1` active le filtre corrigé. */
export function lireFiltres(sp: Parametres): EtatFiltres {
  const famille = lireFamille(lireValeurs(sp, "famille")[0]);
  const tri = lireValeurs(sp, "sort")[0];
  const affichage = lireAffichage(lireValeurs(sp, "affichage")[0]);
  const formatsCorrige = lireValeurs(sp, "format_corrige").filter(
    (valeur): valeur is FormatCorrige => valeur === "brut" || valeur === "guide",
  );
  return {
    ...(affichage ? { affichage } : {}),
    ...(tri === "anciennes" || tri === "concours" ? { tri } : {}),
    ...(famille ? { famille } : {}),
    concours: lireValeurs(sp, "concours"),
    filiere: lireValeurs(sp, "filiere"),
    ...(disciplinesConnues(lireValeurs(sp, "discipline")).length
      ? { discipline: disciplinesConnues(lireValeurs(sp, "discipline")) }
      : {}),
    matiere: lireValeurs(sp, "matiere"),
    annees: lireValeurs(sp, "annee"),
    q: lireValeurs(sp, "q")[0] ?? "",
    corrige: lireValeurs(sp, "corrige")[0] === "1" || formatsCorrige.length > 0,
    ...(formatsCorrige.length ? { formatsCorrige } : {}),
    ...(lireValeurs(sp, "sujet")[0] === "1" ? { sujet: true as const } : {}),
    ...(lireValeurs(sp, "rapport")[0] === "1" ? { rapport: true as const } : {}),
  };
}

/** Changer de catégorie retire les sélections de concours, filière et matière. */
export function etatFamille(etat: EtatFiltres, famille: Famille | undefined): EtatFiltres {
  const suivant: EtatFiltres = { ...etat, concours: [], filiere: [], matiere: [] };
  if (famille) suivant.famille = famille;
  else delete suivant.famille;
  return suivant;
}

/** Libellé de la banque choisie si l'adresse n'en porte qu'une, sinon `null`. */
export function banqueSeule(etat: Pick<EtatFiltres, "concours">): string | null {
  const libelles = new Set(etat.concours.map((valeur) => libelleBanque(valeur)));
  return libelles.size === 1 ? ([...libelles][0] ?? null) : null;
}

/**
 * Lien d'une banque (sans JavaScript) : ne garde que cette banque, ou la retire si
 * c'est déjà la seule choisie. Filière et matière repartent de zéro.
 */
export function etatBanque(etat: EtatFiltres, concours: string): EtatFiltres {
  const cible = libelleBanque(concours);
  return { ...etat, concours: banqueSeule(etat) === cible ? [] : [concours], filiere: [], matiere: [] };
}

/** Une étiquette par valeur distincte (comparée sans accents ni casse). */
function distinctes(valeurs: readonly string[], libelle: (v: string) => string): { valeur: string; libelle: string }[] {
  const vues = new Set<string>();
  return valeurs.flatMap((valeur) => {
    const nom = libelle(valeur);
    const cle = normaliser(nom);
    if (vues.has(cle)) return [];
    vues.add(cle);
    return [{ valeur, libelle: nom }];
  });
}

/** Filtres explicites, affichés en puces retirables. Les libellés viennent des menus. */
export function tagsActifs(etat: EtatFiltres, menus?: Pick<Facettes, "filiere" | "matiere">): TagFiltre[] {
  const tags: TagFiltre[] = [];
  for (const t of distinctes(etat.concours, libelleBanque)) tags.push({ cle: "concours", ...t });
  for (const t of distinctes(etat.filiere, (v) => (menus ? libelleOption(menus.filiere, v) : v))) {
    tags.push({ cle: "filiere", ...t });
  }
  for (const id of etat.discipline ?? []) tags.push({ cle: "discipline", valeur: id, libelle: libelleDiscipline(id) ?? id });
  for (const t of distinctes(etat.matiere, (v) => (menus ? libelleOption(menus.matiere, v) : v))) {
    tags.push({ cle: "matiere", ...t });
  }
  for (const valeur of [...etat.annees].sort((a, b) => b.localeCompare(a))) {
    tags.push({ cle: "annee", valeur, libelle: valeur });
  }
  if (etat.q) tags.push({ cle: "q", valeur: etat.q, libelle: `Recherche : ${etat.q}` });
  if (etat.sujet) tags.push({ cle: "sujet", valeur: "1", libelle: "Avec sujet" });
  if (etat.rapport) tags.push({ cle: "rapport", valeur: "1", libelle: "Avec rapport du jury" });
  if (etat.corrige && !etat.formatsCorrige?.length) tags.push({ cle: "corrige", valeur: "1", libelle: "Avec corrigé" });
  for (const format of etat.formatsCorrige ?? []) {
    tags.push({ cle: "format_corrige", valeur: format, libelle: LIBELLES_FORMAT_CORRIGE[format] });
  }
  return tags;
}

const liste = new Intl.ListFormat("fr", { type: "conjunction" });

/**
 * Titre de la page de résultats, qui décrit la recherche comme une page d'annonces :
 * « Annales : tous les concours », « Annales Ingénieurs : toutes les sessions »,
 * « Annales CCINP MP : session 2025 ». La catégorie s'efface derrière un concours choisi.
 */
export function titreRecherche(etat: EtatFiltres, menus?: Pick<Facettes, "filiere" | "matiere">): string {
  const tags = tagsActifs(etat, menus);
  const valeurs = (cle: TagFiltre["cle"]) => tags.filter((t) => t.cle === cle).map((t) => t.libelle);
  const concours = valeurs("concours");
  const objet = [
    concours.length ? liste.format(concours) : etat.famille ? libelleFamille(etat.famille) : "",
    liste.format(valeurs("filiere")),
    liste.format(valeurs("discipline")),
    liste.format(valeurs("matiere")),
    etat.q ? `« ${etat.q} »` : "",
  ].filter(Boolean);
  const annees = valeurs("annee");
  const debut = ["Annales", etat.corrige ? "corrigées" : "", ...objet].filter(Boolean).join(" ");
  if (annees.length) return `${debut} : ${annees.length > 1 ? "sessions" : "session"} ${liste.format(annees)}`;
  return `${debut} : ${objet.length ? "toutes les sessions" : "tous les concours"}`;
}

/** Retrait immédiat d'une puce, sans passer par le panneau. */
export function retirerTag(etat: EtatFiltres, tag: Pick<TagFiltre, "cle" | "valeur">): EtatFiltres {
  if (tag.cle === "q") return { ...etat, q: "" };
  if (tag.cle === "corrige") return { ...etat, corrige: false, formatsCorrige: undefined };
  if (tag.cle === "sujet" || tag.cle === "rapport") return { ...etat, [tag.cle]: undefined };
  if (tag.cle === "format_corrige") {
    return { ...etat, formatsCorrige: etat.formatsCorrige?.filter((format) => format !== tag.valeur) };
  }
  if (tag.cle === "annee") return { ...etat, annees: etat.annees.filter((a) => a !== tag.valeur) };
  if (tag.cle === "concours") {
    const libelle = libelleBanque(tag.valeur);
    return validerPanneau(etat, "concours", etat.concours.filter((v) => libelleBanque(v) !== libelle));
  }
  const cle = normaliser(tag.valeur);
  return validerPanneau(etat, tag.cle, (etat[tag.cle] ?? []).filter((v) => normaliser(v) !== cle));
}

const CLES_DOCUMENTS: readonly TagFiltre["cle"][] = ["sujet", "rapport", "corrige", "format_corrige"];

/** Libellés des valeurs choisies dans une rubrique, affichés dans son bouton et dans le panneau. */
export function selectionRubrique(
  etat: EtatFiltres,
  rubrique: RubriqueFiltre,
  menus?: Pick<Facettes, "filiere" | "matiere">,
): string[] {
  if (rubrique === "famille") return etat.famille ? [libelleFamille(etat.famille)] : [];
  return tagsActifs(etat, menus)
    .filter((tag) => (rubrique === "documents" ? CLES_DOCUMENTS.includes(tag.cle) : tag.cle === rubrique))
    .map((tag) => tag.libelle);
}

/** Valeur courte d'un bouton : « CCINP », « CCINP +2 », ou null si rien n'est choisi. */
export function resumeSelection(libelles: readonly string[]): string | null {
  if (libelles.length === 0) return null;
  return libelles.length > 1 ? `${libelles[0]} +${libelles.length - 1}` : libelles[0]!;
}

/** Retire tous les choix d'une rubrique (× du bouton), sans toucher aux autres. */
export function viderRubrique(etat: EtatFiltres, rubrique: RubriqueFiltre): EtatFiltres {
  if (rubrique === "famille") return etatFamille(etat, undefined);
  if (rubrique === "documents") {
    const suivant = { ...etat, corrige: false };
    delete suivant.sujet;
    delete suivant.rapport;
    delete suivant.formatsCorrige;
    return suivant;
  }
  return tagsActifs(etat)
    .filter((tag) => tag.cle === rubrique)
    .reduce((courant, tag) => retirerTag(courant, tag), etat);
}

/** Aucun filtre ni recherche. L'adresse nue affiche toutes les sessions. */
export function toutSupprimer(): EtatFiltres {
  return { concours: [], filiere: [], matiere: [], annees: [], q: "", corrige: false };
}

/** Remet les filtres à zéro en gardant la recherche, le tri et la présentation. */
export function effacerFiltres(etat: EtatFiltres): EtatFiltres {
  return {
    ...toutSupprimer(),
    q: etat.q,
    ...(etat.affichage ? { affichage: etat.affichage } : {}),
    ...(etat.tri ? { tri: etat.tri } : {}),
  };
}

/** Nombre de filtres posés (pastille du bouton « Filtres »), recherche exclue. */
export function nombreFiltres(etat: EtatFiltres): number {
  return tagsActifs(etat).filter((tag) => tag.cle !== "q").length + Number(Boolean(etat.famille));
}

/**
 * Pose les choix d'une rubrique sans toucher aux autres. Les menus comptent chaque choix
 * avec les autres filtres posés (`facettes`) : une matière choisie d'abord reste donc posée
 * quand on ajoute un concours ou une filière, et le résultat égale l'effectif annoncé.
 * Seule la catégorie repart de zéro (`etatFamille`), comme ses effectifs.
 */
export function validerPanneau(etat: EtatFiltres, cle: CleFiltre, cochees: readonly string[]): EtatFiltres {
  const valeurs = uniques(cochees);
  return cle === "annee" ? { ...etat, annees: valeurs } : { ...etat, [cle]: valeurs };
}

/** Paramètres de la page. Une valeur répétée répète la clé. */
export function serialiserFiltres(etat: EtatFiltres): string {
  const params = new URLSearchParams();
  if (etat.famille) params.append("famille", etat.famille);
  for (const valeur of etat.concours) params.append("concours", valeur);
  for (const valeur of etat.filiere) params.append("filiere", valeur);
  for (const valeur of etat.discipline ?? []) params.append("discipline", valeur);
  for (const valeur of etat.matiere) params.append("matiere", valeur);
  for (const valeur of etat.annees) params.append("annee", valeur);
  if (etat.q) params.append("q", etat.q);
  if (etat.sujet) params.append("sujet", "1");
  if (etat.rapport) params.append("rapport", "1");
  if (etat.corrige) params.append("corrige", "1");
  for (const format of etat.formatsCorrige ?? []) params.append("format_corrige", format);
  if (etat.tri) params.append("sort", etat.tri);
  if (etat.affichage) params.append("affichage", etat.affichage);
  return params.toString();
}

export function hrefFiltres(etat: EtatFiltres): string {
  const serie = serialiserFiltres(etat);
  return serie ? `${CHEMIN_CATALOGUE}?${serie}` : CHEMIN_CATALOGUE;
}

export function hrefPage(etat: EtatFiltres, page: number): string {
  const base = hrefFiltres(etat);
  if (page <= 1) return base;
  return `${base}${base.includes("?") ? "&" : "?"}page=${page}`;
}

/** Une seule valeur distincte (comparée sans accents ni casse), sinon `[]`. */
function seule(valeurs: readonly string[]): string[] {
  return new Set(valeurs.map(normaliser)).size === 1 ? [valeurs[0]!] : [];
}

/**
 * Part indexable d'une recherche : une banque (et sa catégorie, comme le fil
 * d'Ariane des fiches), une filière, une session ; sans banque, la catégorie.
 * Mot-clé, matière, documents, tri et présentation n'ont pas d'adresse propre :
 * la page canonique est cette part, et `/epreuves` quand il n'en reste rien.
 */
export function etatReferencable(etat: EtatFiltres): EtatFiltres {
  const banque = banqueSeule(etat);
  const famille = banque ? familleBanque(banque) : etat.famille;
  return {
    ...toutSupprimer(),
    ...(famille ? { famille } : {}),
    concours: banque ? [banque] : [],
    filiere: seule(etat.filiere),
    annees: seule(etat.annees),
  };
}

/** Pages de catalogue du plan du site : chaque banque, banque × filière, banque × filière × session. */
export function cheminsCatalogue(
  fiches: readonly { concours: string; filiere_libelle: string; annee: number }[],
): string[] {
  const chemins = new Set<string>();
  for (const f of fiches) {
    const banque = libelleBanque(f.concours);
    const base = etatReferencable({ ...toutSupprimer(), concours: [banque] });
    chemins.add(hrefFiltres(base));
    chemins.add(hrefFiltres({ ...base, filiere: [f.filiere_libelle] }));
    chemins.add(hrefFiltres({ ...base, filiere: [f.filiere_libelle], annees: [String(f.annee)] }));
  }
  return [...chemins].sort();
}
