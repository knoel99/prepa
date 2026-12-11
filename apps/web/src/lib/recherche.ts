/**
 * Catalogue servi comme un instantané (`GET /api/catalog/instantane/`, `lib/instantane.ts`) :
 * filtres, recherche, facettes, tri, pagination et épreuves similaires, en fonctions pures.
 *
 * ponytail : tout le catalogue (~1 500 fiches) est filtré en mémoire à chaque rendu —
 * passer à un index (ou laisser l'API filtrer) si le catalogue dépasse ~50 000 fiches.
 */

import { comparerBanques, familleBanque, FAMILLES, libelleBanque, type Famille } from "./banques.ts";
import type { EtatFiltres, Tri } from "./filtres.ts";

/** Ligne de l'instantané, contrat v1 (`apps/api/catalog/instantane.py`). */
export type FicheInstantane = {
  slug: string;
  /** Libellé canonique (« X », « Centrale-Supélec ») : `libelleBanque` pour l'écran. */
  concours: string;
  filiere: string;
  filiere_libelle: string;
  matiere: string;
  matiere_libelle: string;
  /** Grandes matières décidées par la table de l'API (`bellecopie.corpus.disciplines`) ; vide ou absent : on devine. */
  disciplines?: string[];
  annee: number;
  /** Date d'ajout au catalogue (ISO 8601, contrat v1) ; absente d'un instantané ancien. */
  ajoute_le?: string;
  sujet: boolean;
  apercu_sujet?: boolean;
  apercu_corrige?: boolean;
  rapport: boolean;
  corrige_brut: boolean;
  corrige_guide: boolean;
  /** Relecture par une autre IA attestée pour un corrigé publié ; absente d'un instantané ancien. */
  corrige_relu?: boolean;
  copie_ia: boolean;
};

export type Instantane = { version: number; genere_le: string; fiches: FicheInstantane[] };

/** Session courante : son rapport du jury est « à paraître ». */
export const SESSION_COURANTE = 2026;

/** Épreuves par page du catalogue. */
export const TAILLE_PAGE = 40;

/** Tuiles par page de la vue Sessions. */
export const TAILLE_PAGE_SESSIONS = 12;

// ------------------------------------------------------------ Normalisation

/**
 * Forme comparable : accents retirés (NFD), casse ignorée, tout ce qui n'est ni
 * lettre ni chiffre (tiret, apostrophe, tiret long) devient une espace.
 */
// Mémoire bornée de `normaliser` : les mêmes concours, filières et matières reviennent pour
// chacune des ~4 000 fiches à chaque page ; la décomposition Unicode et les expressions
// régulières pesaient, avec le ramasse-miettes qu'elles entraînent, une bonne part du temps
// processeur du front. Vidée au-delà de 50 000 entrées (recherches libres des visiteurs).
const normalisees = new Map<string, string>();

export function normaliser(valeur: string): string {
  const vu = normalisees.get(valeur);
  if (vu !== undefined) return vu;
  const resultat = valeur
    .normalize("NFD")
    .replace(/\p{M}/gu, "")
    .toLocaleLowerCase("fr")
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
  if (normalisees.size >= 50_000) normalisees.clear();
  normalisees.set(valeur, resultat);
  return resultat;
}

/** Mots d'une recherche, normalisés. */
export function motsRecherche(q: string): string[] {
  return normaliser(q).split(" ").filter(Boolean);
}

const textesFiches = new WeakMap<FicheInstantane, string>();

/** Texte cherché d'une fiche : concours, filière, matière et année (gardé par fiche de l'instantané). */
function texteFiche(f: FicheInstantane): string {
  const vu = textesFiches.get(f);
  if (vu !== undefined) return vu;
  const texte = ` ${normaliser(
    [libelleBanque(f.concours), f.concours, f.filiere, f.filiere_libelle, f.matiere, f.matiere_libelle, f.annee].join(" "),
  )}`;
  textesFiches.set(f, texte);
  return texte;
}

/** Vrai si chaque mot commence un mot de la fiche (« centrale physique », « phys 2024 »). */
export function correspond(f: FicheInstantane, mots: readonly string[]): boolean {
  if (mots.length === 0) return true;
  const texte = texteFiche(f);
  return mots.every((mot) => texte.includes(` ${mot}`));
}

/**
 * Filières d'une fiche, pour le filtre. Une liste de sigles (« MP-MPI ») vaut chacun
 * de ses sigles ; une filière écrite en toutes lettres reste entière.
 */
export function filieresFiche(f: Pick<FicheInstantane, "filiere_libelle">): string[] {
  const parties = f.filiere_libelle.split("-");
  if (parties.length > 1 && parties.every((p) => /^[A-Z0-9]{1,5}$/.test(p))) return parties;
  return [f.filiere_libelle];
}

export function aUnCorrige(f: FicheInstantane): boolean {
  return f.corrige_brut || f.corrige_guide || f.copie_ia;
}

// ------------------------------------------------------------- Disciplines

/**
 * Grandes matières du filtre « Matière » : des centaines d'intitulés d'épreuve
 * (« Maths 2 », « Physique-chimie (spécialité) — jour 1 », « C4B41 — admissibilité — … »)
 * rangés en une douzaine de disciplines. Motifs sur le libellé normalisé (`normaliser`) ;
 * une épreuve peut relever de plusieurs disciplines (« Physique-chimie »).
 */
export const DISCIPLINES = [
  { id: "maths", libelle: "Mathématiques", motif: /\bmath|\balgebre|probabilit|statisti|geometri|methodes de calcul/ },
  { id: "physique", libelle: "Physique", motif: /physique|tlspcl|\bstl\b/ },
  { id: "chimie", libelle: "Chimie", motif: /chimi|tlspcl|scbph|\bstl\b/ },
  {
    id: "informatique",
    libelle: "Informatique",
    motif:
      /informatique|informaticien|\bnsi\b|algorithm|programmation|numerique|\breseaux?\b|traitement de donnees|technologies de l information|information geographique/,
  },
  {
    id: "ingenieur",
    libelle: "Sciences de l'ingénieur",
    motif:
      /industriel|sciences de l ingenieur|\bsi\b|\bsti2d\b|mecaniq|electr|automati|\btechnologie\b|modelisation|materiaux|instrument|controle commande|\bgenie\b|\bbati(ment)?s?\b|travaux|chauffage|climatisation|maintenance|energie/,
  },
  {
    id: "biologie",
    libelle: "Biologie et géologie",
    motif:
      /biolog|\bsvt\b|sciences de la vie|sciences de la terre|geoscience|\b(du|le) vivant\b|biotechnolog|geolog|ecolog|agronom|zootechn|vegetal|animal|geo naturel|paysag|\bstav\b|\bstl\b|tl3b|scbph/,
  },
  { id: "sante", libelle: "Santé et social", motif: /medec|pharmac|\bsante\b|sanitaire|physiopatholog|praticien|odontolog|maieut|infirm|paramedic|\bst2s\b|scbph/ },
  {
    id: "lettres",
    libelle: "Français et philosophie",
    motif:
      /\bfrancais\b|(composition|expression|langue) francaise|philosoph|\blettres\b|litterat|\bhlp\b|\blatine?\b|\bgrec(que)?\b|humanites|commentaire de texte/,
  },
  {
    id: "langues",
    libelle: "Langues",
    motif: /anglais|allemand|espagnol|arabe|italien|chinois|russe|portugais|japonais|hebreu|polonais|langue|\bllcer\b|\blv[ae12]?\b|traduction|\bversion\b/,
  },
  {
    id: "culture",
    libelle: "Culture générale et synthèse",
    motif: /culture generale|redaction|synthese de|note de synthese|questions? contemporaines?|question de societe|production ecrite|resume|contraction|dissertation|expression ecrite/,
  },
  {
    id: "arts",
    libelle: "Arts",
    motif:
      /\barts?\b|artistiq|spectacle|musique|cinema|\bdanse\b|theatre|arts plastiques|\bs2tmd\b|tmdcs|\bstd2a\b|image et du son|graphis|infographi|maquettiste|photograph|audiovisuel|femis|louis lumiere/,
  },
  { id: "histoire", libelle: "Histoire et géographie", motif: /histoire(?! naturelle)|geograph|\bhggsp\b|\bhggmc\b|geopolit|archeo|archiv/ },
  {
    id: "economie",
    libelle: "Économie, droit et sciences sociales",
    motif:
      /econom|^ses\b|serie ses\b|\besh\b|\bgestion\b|\bdroit\b|management|comptab|financ|juridiq|marketing|\bstmg\b|\bsthr\b|\bmgde|\bmgmsgn|sciences sociales|sociolog|psycholog|enquetes|magistrat|\bdsgj\b|\bdgfip\b/,
  },
  { id: "autres", libelle: "Autres épreuves", motif: /(?!)/ },
] as const;

export type Discipline = (typeof DISCIPLINES)[number]["id"];
const LIBELLES_DISCIPLINE = new Map<string, string>(DISCIPLINES.map((d) => [d.id, d.libelle]));
export const libelleDiscipline = (id: string): string | undefined => LIBELLES_DISCIPLINE.get(id);

/**
 * Concours ITRF : la BAP (branche d'activité professionnelle) du code « G4A46 », lettre
 * puis famille : en BAP G, seule la famille A (patrimoine immobilier, bâtiment) est une
 * matière ; logistique, restauration et prévention restent « autres ».
 */
const BAP: Readonly<Record<string, Discipline>> = {
  a: "biologie",
  b: "chimie",
  c: "ingenieur",
  d: "economie",
  e: "informatique",
  fc: "arts",
  fd: "arts",
  ga: "ingenieur",
  j: "economie",
};

/** « Sciences » seul : au brevet, physique-chimie, SVT et technologie ; ailleurs (photographie), la physique. */
const SCIENCES_DNB: Discipline[] = ["physique", "chimie", "biologie", "ingenieur"];

const SERIES_BAC = /\b(STI2D|STL|STMG|ST2S|STHR|S2TMD|STD2A|STAV|Biotechnologies)\b/gi;

const disciplinesCache = new WeakMap<FicheInstantane, Discipline[]>();

/** Disciplines de la table de l'API, dans l'ordre publié. */
export function disciplinesPubliees(fiche: Pick<FicheInstantane, "disciplines">): Discipline[] {
  return (fiche.disciplines ?? []).filter((id): id is Discipline => LIBELLES_DISCIPLINE.has(id));
}

/**
 * Disciplines d'une épreuve : celles de la table de l'API (`f.disciplines`) quand elle la
 * connaît ; sinon, en secours, devinées d'après son intitulé, sinon sa filière (enseignement :
 * « Épreuve disciplinaire » en filière Maths ; bac technologique : la série STMG, ST2S…),
 * sinon le nom du concours (EVC des praticiens, Fémis, olympiades), sinon la BAP d'un
 * code ITRF, sinon « autres ».
 */
export function disciplinesFiche(f: FicheInstantane): Discipline[] {
  const deja = disciplinesCache.get(f);
  if (deja) return deja;
  const table = disciplinesPubliees(f);
  if (table.length) {
    disciplinesCache.set(f, table);
    return table;
  }
  // ITRF (« G4A46 — admissibilité — univ X — métier ») : le code et le métier seulement, les
  // morceaux du milieu nomment l'établissement (« Muséum d'Histoire naturelle »). Ailleurs, une
  // série nommée dans un suffixe (« Mathématiques — STI2D & STL ») ne compte que par la filière.
  const [tete = "", ...suite] = f.matiere_libelle.split(" — ");
  const morceaux = /^[A-J]\d[A-Z]\d{2}$/.test(tete)
    ? [tete, suite.length > 1 ? (suite.at(-1) ?? "") : ""]
    : [tete, ...suite.map((s) => s.replace(SERIES_BAC, ""))];
  // « ingénieur-e » est un grade ITRF, pas une matière ; « hors mathématiques » exclut.
  const intitule = normaliser(morceaux.join(" ")).replace(/\bingenieur e\b/g, "").replace(/\bhors \S+/g, "").trim();
  const parMotif = (texte: string) => DISCIPLINES.filter((d) => d.motif.test(texte)).map((d) => d.id);
  let ids: Discipline[] =
    intitule === "sciences" ? (normaliser(f.concours) === "dnb" ? SCIENCES_DNB : ["physique"]) : parMotif(intitule);
  if (ids.length === 0) ids = parMotif(normaliser(f.filiere_libelle));
  // « Bac technologique » nommerait la technologie pour toutes ses séries.
  if (ids.length === 0) ids = parMotif(normaliser(f.concours).replace("bac technologique", ""));
  if (ids.length === 0) {
    const code = /^([a-j])\d([a-z])\d{2}\b/.exec(intitule);
    const discipline = code ? (BAP[`${code[1]}${code[2]}`] ?? BAP[code[1]!]) : undefined;
    ids = discipline ? [discipline] : [];
  }
  const resultat: Discipline[] = ids.length ? ids : ["autres"];
  disciplinesCache.set(f, resultat);
  return resultat;
}

// ------------------------------------------------------------------ Filtres

type Critere = Pick<
  EtatFiltres,
  | "famille"
  | "concours"
  | "filiere"
  | "discipline"
  | "matiere"
  | "annees"
  | "q"
  | "corrige"
  | "formatsCorrige"
  | "sujet"
  | "rapport"
>;

function ensemble(valeurs: readonly string[]): Set<string> {
  return new Set(valeurs.map(normaliser).filter(Boolean));
}

/** Prédicat des filtres : dans une clé, l'union ; d'une clé à l'autre, l'intersection. */
export function predicat(etat: Critere): (f: FicheInstantane) => boolean {
  const concours = ensemble(etat.concours.map(libelleBanque));
  const filieres = ensemble(etat.filiere);
  const disciplines = new Set(etat.discipline ?? []);
  const matieres = ensemble(etat.matiere);
  const annees = new Set(etat.annees.filter((a) => /^\d{4}$/.test(a)).map(Number));
  // Des sessions demandées, toutes illisibles : rien ne convient.
  const aucuneAnnee = etat.annees.length > 0 && annees.size === 0;
  const mots = motsRecherche(etat.q);
  const formats = etat.formatsCorrige ?? [];
  return (f) =>
    !aucuneAnnee &&
    (!etat.famille || familleBanque(f.concours) === etat.famille) &&
    (concours.size === 0 || concours.has(normaliser(libelleBanque(f.concours)))) &&
    (filieres.size === 0 ||
      filieres.has(normaliser(f.filiere)) ||
      filieresFiche(f).some((p) => filieres.has(normaliser(p)))) &&
    (disciplines.size === 0 || disciplinesFiche(f).some((d) => disciplines.has(d))) &&
    (matieres.size === 0 || matieres.has(normaliser(f.matiere)) || matieres.has(normaliser(f.matiere_libelle))) &&
    (annees.size === 0 || annees.has(f.annee)) &&
    (!etat.corrige || aUnCorrige(f)) &&
    (formats.length === 0 || formats.some((format) => f[`corrige_${format}`])) &&
    (!etat.sujet || f.sujet) &&
    (!etat.rapport || f.rapport) &&
    correspond(f, mots);
}

export function filtrer(fiches: readonly FicheInstantane[], etat: Critere): FicheInstantane[] {
  return fiches.filter(predicat(etat));
}

// ------------------------------------------------------------------ Facettes

export type OptionFacette = { valeur: string; libelle: string; nombre: number };

export type Facettes = {
  famille: OptionFacette[];
  concours: OptionFacette[];
  filiere: OptionFacette[];
  discipline: OptionFacette[];
  matiere: OptionFacette[];
  annee: OptionFacette[];
};

const collateur = new Intl.Collator("fr", { sensitivity: "base", numeric: true }).compare;

/** Slug d'URL (« maths-a ») de préférence au libellé (« Maths A ») pour une même matière. */
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

function compter(
  fiches: readonly FicheInstantane[],
  cles: (f: FicheInstantane) => { cle: string; valeur: string; libelle: string }[],
): OptionFacette[] {
  const vus = new Map<string, OptionFacette>();
  for (const f of fiches) {
    for (const { cle, valeur, libelle } of cles(f)) {
      const deja = vus.get(cle);
      if (!deja) vus.set(cle, { valeur, libelle, nombre: 1 });
      else {
        deja.nombre += 1;
        if (SLUG.test(valeur) && !SLUG.test(deja.valeur)) deja.valeur = valeur;
      }
    }
  }
  return [...vus.values()].sort((a, b) => collateur(a.libelle, b.libelle));
}

/**
 * Effectif de chaque choix des menus : une clé se compte avec tous les autres
 * filtres posés, sauf elle-même (changer de catégorie vide aussi concours, filière
 * et matière, comme le panneau).
 */
export function facettes(fiches: readonly FicheInstantane[], etat: Critere): Facettes {
  const sans = (modif: Partial<Critere>) => filtrer(fiches, { ...etat, ...modif });
  return {
    famille: compter(sans({ famille: undefined, concours: [], filiere: [], matiere: [] }), (f) => {
      const famille = familleBanque(f.concours);
      const libelle = FAMILLES.find((item) => item.id === famille)?.libelle;
      return famille && libelle ? [{ cle: famille, valeur: famille, libelle }] : [];
    }),
    concours: compter(sans({ concours: [] }), (f) => {
      const libelle = libelleBanque(f.concours);
      return [{ cle: normaliser(libelle), valeur: libelle, libelle }];
    }),
    filiere: compter(sans({ filiere: [] }), (f) =>
      filieresFiche(f).map((p) => ({ cle: normaliser(p), valeur: p, libelle: p })),
    ),
    discipline: compter(sans({ discipline: [] }), (f) =>
      disciplinesFiche(f).map((id) => ({ cle: id, valeur: id, libelle: libelleDiscipline(id) ?? id })),
    ),
    matiere: compter(sans({ matiere: [] }), (f) => [
      { cle: normaliser(f.matiere_libelle), valeur: f.matiere, libelle: f.matiere_libelle },
    ]),
    annee: compter(sans({ annees: [] }), (f) => [{ cle: String(f.annee), valeur: String(f.annee), libelle: String(f.annee) }]),
  };
}

/**
 * Menus envoyés avec la page du catalogue : tous, sauf les épreuves (plus de 1 300
 * choix, 191 Ko de la page de 383 Ko mesurée le 25 novembre 2026), réduites à celles
 * déjà choisies, utiles aux puces et au titre. Le panneau Filtres demande la liste
 * complète à `/epreuves/compte` quand il s'ouvre.
 */
export function menusPage(menus: Facettes, etat: Pick<Critere, "matiere">): Facettes {
  const choisies = new Set(etat.matiere.map(normaliser));
  return {
    ...menus,
    matiere: menus.matiere.filter((o) => choisies.has(normaliser(o.valeur)) || choisies.has(normaliser(o.libelle))),
  };
}

/** Libellé d'une valeur d'adresse d'après les menus ; à défaut, la valeur telle quelle. */
export function libelleOption(options: readonly OptionFacette[], valeur: string): string {
  const cle = normaliser(valeur);
  return options.find((o) => normaliser(o.valeur) === cle || normaliser(o.libelle) === cle)?.libelle ?? valeur;
}

// ------------------------------------------------------------- Tri et pages

function parConcours(a: FicheInstantane, b: FicheInstantane): number {
  return comparerBanques(libelleBanque(a.concours), libelleBanque(b.concours));
}

// Même ordre que `localeCompare` sans argument, sans recréer un collateur ICU à chaque appel.
const collateurSlug = new Intl.Collator().compare;

function suite(a: FicheInstantane, b: FicheInstantane): number {
  return (
    collateur(a.filiere_libelle, b.filiere_libelle) ||
    collateur(a.matiere_libelle, b.matiere_libelle) ||
    collateurSlug(a.slug, b.slug)
  );
}

/** `recentes` (défaut) : session décroissante ; `anciennes` : croissante ; `concours` : A → Z. */
export function trier(fiches: readonly FicheInstantane[], tri: Tri = "recentes"): FicheInstantane[] {
  const ordre =
    tri === "concours"
      ? (a: FicheInstantane, b: FicheInstantane) =>
          collateur(libelleBanque(a.concours), libelleBanque(b.concours)) || b.annee - a.annee || suite(a, b)
      : (a: FicheInstantane, b: FicheInstantane) =>
          (tri === "anciennes" ? a.annee - b.annee : b.annee - a.annee) || parConcours(a, b) || suite(a, b);
  return [...fiches].sort(ordre);
}

export type PageResultats<T> = { elements: T[]; page: number; pages: number; total: number };

/** Une page (numérotée à partir de 1, ramenée dans les bornes). */
export function paginer<T>(liste: readonly T[], page: number, taille = TAILLE_PAGE): PageResultats<T> {
  const pages = Math.max(1, Math.ceil(liste.length / taille));
  const courante = Math.min(Math.max(1, Math.floor(page) || 1), pages);
  return { elements: liste.slice((courante - 1) * taille, courante * taille), page: courante, pages, total: liste.length };
}

/** Numéros affichés : la première, la dernière et deux voisines de la courante ; `null` = « … ». */
export function numerosPages(page: number, pages: number): (number | null)[] {
  const gardes = [...new Set([1, page - 2, page - 1, page, page + 1, page + 2, pages])]
    .filter((n) => n >= 1 && n <= pages)
    .sort((a, b) => a - b);
  const sortie: (number | null)[] = [];
  for (const n of gardes) {
    const dernier = sortie.at(-1);
    if (typeof dernier === "number" && n - dernier > 1) sortie.push(null);
    sortie.push(n);
  }
  return sortie;
}

// ------------------------------------------------------------- Cartes

export type TonPiece = "accent" | "neutre" | "jury";
export type PieceFiche = { libelle: string; ton: TonPiece };

/** Pastilles des documents publiés. Rien n'est inventé : seulement les drapeaux de l'instantané. */
export function documentsFiche(f: FicheInstantane, session = SESSION_COURANTE): PieceFiche[] {
  const pieces: PieceFiche[] = [];
  if (f.sujet) pieces.push({ libelle: "Sujet", ton: "neutre" });
  if (f.corrige_guide) pieces.push({ libelle: "Corrigé guidé", ton: "accent" });
  if (f.corrige_brut) pieces.push({ libelle: "Corrigé brut", ton: "accent" });
  if (!f.corrige_guide && !f.corrige_brut && f.copie_ia) pieces.push({ libelle: "Corrigé IA", ton: "accent" });
  if (f.rapport) pieces.push({ libelle: "Rapport du jury", ton: "jury" });
  else if (f.annee === session) pieces.push({ libelle: "Rapport à paraître", ton: "neutre" });
  return pieces;
}

/**
 * Contenu d'une carte, façon offre d'emploi : seulement ce qui distingue une fiche
 * de sa voisine. Badge en tête s'il dit quelque chose, matière en titre, filière et
 * session (en gras), une note grise seulement quand il manque un document, banque
 * sauf liste déjà filtrée dessus.
 */
export type ContenuCarte = {
  badge: string | null;
  titre: string;
  /** Filière, absente quand elle répète la banque. */
  filiere: string | null;
  session: number;
  note: string | null;
  /** Banque affichée sous la carte ; `null` quand la liste est filtrée sur un seul concours. */
  banque: string | null;
};

/**
 * Note grise, seulement quand le rapport du jury manque : l'absence de corrigé se lit
 * déjà à l'absence de badge, et la répéter sur chaque carte ne distinguerait rien.
 */
function noteManque(f: FicheInstantane, session: number): string | null {
  if (f.rapport) return null;
  if (!aUnCorrige(f) && f.sujet) return "Sujet seul";
  return f.annee === session ? "Rapport à paraître" : "Sans rapport du jury";
}

export function lignesCarte(
  f: FicheInstantane,
  { sansBanque = false, session = SESSION_COURANTE }: { sansBanque?: boolean; session?: number } = {},
): ContenuCarte {
  const banque = libelleBanque(f.concours);
  return {
    badge: f.corrige_guide ? "Corrigé guidé" : f.copie_ia ? "Copie IA" : null,
    titre: f.matiere_libelle,
    filiere: f.filiere_libelle && f.filiere_libelle !== banque ? f.filiere_libelle : null,
    session: f.annee,
    note: noteManque(f, session),
    banque: sansBanque ? null : banque,
  };
}

/** Une session d'un concours et d'une filière : la tuile de la vue Sessions. */
export type GroupeSession = {
  cle: string;
  /** Libellé de la banque (« CCINP »). */
  concours: string;
  /** Code de l'instantané, pour le logo. */
  code: string;
  /** Filière, absente quand elle répète la banque. */
  filiere: string | null;
  session: number;
  /** Ligne grise, seulement si elle apprend quelque chose : corrigés guidés, rapport absent. */
  synthese: string | null;
  fiches: FicheInstantane[];
};

function syntheseSession(fiches: readonly FicheInstantane[], session: number): string | null {
  const parties: string[] = [];
  const guides = fiches.filter((f) => f.corrige_guide).length;
  if (guides > 0) {
    parties.push(`${guides} corrigé${guides > 1 ? "s" : ""} guidé${guides > 1 ? "s" : ""} sur ${fiches.length}`);
  }
  if (fiches.every((f) => !f.rapport)) {
    parties.push(fiches[0]?.annee === session ? "Rapport du jury à paraître" : "Sans rapport du jury");
  }
  return parties.length ? parties.join(" · ") : null;
}

/**
 * Vue Sessions : les fiches (déjà filtrées et triées) regroupées par concours ·
 * filière · session, dans l'ordre de leur première apparition (donc du tri choisi).
 * Chaque épreuve n'apparaît qu'une fois, sans répéter concours, filière ni session.
 */
export function regrouperSessions(fiches: readonly FicheInstantane[], session = SESSION_COURANTE): GroupeSession[] {
  const groupes = new Map<string, GroupeSession>();
  for (const f of fiches) {
    const concours = libelleBanque(f.concours);
    const cle = `${normaliser(concours)}|${normaliser(f.filiere_libelle)}|${f.annee}`;
    let groupe = groupes.get(cle);
    if (!groupe) {
      groupe = {
        cle,
        concours,
        code: f.concours,
        filiere: f.filiere_libelle && f.filiere_libelle !== concours ? f.filiere_libelle : null,
        session: f.annee,
        synthese: null,
        fiches: [],
      };
      groupes.set(cle, groupe);
    }
    groupe.fiches.push(f);
  }
  return [...groupes.values()].map((g) => ({ ...g, synthese: syntheseSession(g.fiches, session) }));
}

/** Onglets de la fiche d'après l'instantané (même règle que `ongletDisponible`). */
export function ongletsFiche(f: FicheInstantane): { sujet: boolean; rapport: boolean; corrige: boolean; copie: boolean } {
  const publie = f.corrige_brut || f.corrige_guide;
  return { sujet: f.sujet, rapport: f.rapport, corrige: publie, copie: !publie && f.copie_ia };
}

/**
 * Épreuves similaires : même banque et même filière ; la même matière d'abord
 * (sessions les plus proches), puis les autres matières de la même session.
 */
export function similaires(fiches: readonly FicheInstantane[], slug: string, nombre = 8): FicheInstantane[] {
  const ref = fiches.find((f) => f.slug === slug);
  if (!ref) return [];
  const banque = libelleBanque(ref.concours);
  const matiere = normaliser(ref.matiere_libelle);
  const proches = fiches.filter(
    (f) => f.slug !== slug && libelleBanque(f.concours) === banque && normaliser(f.filiere) === normaliser(ref.filiere),
  );
  const rang = (f: FicheInstantane) => (normaliser(f.matiere_libelle) === matiere ? 0 : 1);
  return proches
    .sort(
      (a, b) =>
        rang(a) - rang(b) ||
        Math.abs(a.annee - ref.annee) - Math.abs(b.annee - ref.annee) ||
        b.annee - a.annee ||
        collateur(a.matiere_libelle, b.matiere_libelle),
    )
    .slice(0, nombre);
}

// ------------------------------------------------------------------ Accueil

export type Effectif<T extends string = string> = { id: T; libelle: string; nombre: number; corrigees: number };

/**
 * Calcul gardé pour un instantané donné : le menu des catégories et le pied de page
 * sont rendus à chaque page, alors que leur résultat ne change qu'avec l'instantané
 * (une seule copie par processus, relue au plus chaque minute). Le résultat est
 * partagé : les appelants le lisent sans le modifier.
 */
function parInstantane<R>(calcul: (fiches: readonly FicheInstantane[]) => R): (fiches: readonly FicheInstantane[]) => R {
  const memo = new WeakMap<readonly FicheInstantane[], R>();
  return (fiches) => {
    if (memo.has(fiches)) return memo.get(fiches) as R;
    const resultat = calcul(fiches);
    memo.set(fiches, resultat);
    return resultat;
  };
}

/** Familles présentes et leurs effectifs, dans l'ordre d'affichage. */
export const effectifsFamilles = parInstantane((fiches): Effectif<Famille>[] =>
  FAMILLES.map(({ id, libelle }) => {
    const membres = fiches.filter((f) => familleBanque(f.concours) === id);
    return { id, libelle, nombre: membres.length, corrigees: membres.filter(aUnCorrige).length };
  }).filter((e) => e.nombre > 0),
);

export type TuileConcours = Effectif & { famille?: Famille };

/**
 * Une tuile par banque affichée, classée par nombre d'épreuves puis d'épreuves
 * corrigées. La Démo ne sort que si rien d'autre n'est publié.
 */
export const tuilesConcours = parInstantane((fiches): TuileConcours[] => {
  const parBanque = new Map<string, TuileConcours>();
  for (const f of fiches) {
    const libelle = libelleBanque(f.concours);
    const tuile = parBanque.get(libelle) ?? { id: libelle, libelle, nombre: 0, corrigees: 0, famille: familleBanque(f.concours) };
    tuile.nombre += 1;
    if (aUnCorrige(f)) tuile.corrigees += 1;
    parBanque.set(libelle, tuile);
  }
  const toutes = [...parBanque.values()];
  const reelles = toutes.filter((t) => t.libelle !== "Démo");
  return (reelles.length > 0 ? reelles : toutes).sort(
    (a, b) => b.nombre - a.nombre || b.corrigees - a.corrigees || comparerBanques(a.libelle, b.libelle),
  );
});

/** Épreuves récentes et variées : la plus récente de chaque banque d'abord, Démo en dernier recours. */
export function recentes(fiches: readonly FicheInstantane[], nombre = 8): FicheInstantane[] {
  const reelles = fiches.filter((f) => libelleBanque(f.concours) !== "Démo");
  const source = trier(reelles.length > 0 ? reelles : fiches);
  const vus = new Set<string>();
  const premiers: FicheInstantane[] = [];
  const reste: FicheInstantane[] = [];
  for (const f of source) {
    const cle = libelleBanque(f.concours);
    (vus.has(cle) ? reste : premiers).push(f);
    vus.add(cle);
  }
  return [...premiers, ...reste].slice(0, nombre);
}

/**
 * Dernières fiches ajoutées au catalogue : `ajoute_le` décroissant, repli sur la
 * session décroissante quand l'instantané ne porte pas la date d'ajout.
 */
export function ajoutees(fiches: readonly FicheInstantane[], nombre = 8): FicheInstantane[] {
  return [...fiches]
    .sort((a, b) => (b.ajoute_le ?? "").localeCompare(a.ajoute_le ?? "") || b.annee - a.annee)
    .slice(0, nombre);
}

// ------------------------------------------------------------- Pied de page

export type ColonnePied = { id: Famille; libelle: string; concours: string[] };

/** Colonnes du pied de page : une par famille présente, ses banques par ordre d'affichage. */
export const colonnesPied = parInstantane((fiches): ColonnePied[] => {
  const tuiles = tuilesConcours(fiches);
  return effectifsFamilles(fiches)
    .map(({ id, libelle }) => ({
      id,
      libelle,
      concours: tuiles.filter((t) => t.famille === id).map((t) => t.libelle).sort(comparerBanques),
    }))
    .filter((colonne) => colonne.concours.length > 0);
});
