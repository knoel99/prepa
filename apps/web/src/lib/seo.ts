import { libelleConcoursSession } from "./banques.ts";
import { hrefModeCorrige, modeCorrige, type ModeCorrige } from "./corriges.ts";
import { ongletActif, type Onglet } from "./onglets.ts";
import type { FicheInstantane } from "./recherche.ts";
import { MARQUE, SITE_URL } from "./marque.ts";

export { SITE_URL };

export type ImageMeta = { url: string; width: number; height: number; alt: string };

export type MetaPage = {
  title: string | { absolute: string };
  description?: string;
  alternates?: {
    canonical?: string;
    types?: Record<string, string>;
  };
  robots?: { index: boolean; follow: boolean };
  openGraph?: {
    type?: "website";
    siteName?: string;
    locale?: string;
    title?: string;
    description?: string;
    url?: string;
    images?: ImageMeta[];
  };
  twitter?: {
    card?: "summary_large_image";
    title?: string;
    description?: string;
    images?: ImageMeta[];
  };
};

export const DESCRIPTION_SITE =
  "Sujets des concours scientifiques transcrits par IA, rapports du jury et corrigés rédigés par IA, réunis par épreuve. Lecture libre, sans compte.";

/** Titre de la page `/epreuves` (le catalogue), distinct de la marque. */
export const TITRE_CATALOGUE = "Annales corrigées";

export const DESCRIPTION_CATALOGUE =
  "Annales corrigées des concours : sujets, rapports de jury et corrigés, épreuve par épreuve.";

const OG = {
  type: "website" as const,
  siteName: MARQUE,
  locale: "fr_FR",
};

export function premierParam(valeur: string | string[] | undefined): string | undefined {
  return Array.isArray(valeur) ? valeur[0] : valeur;
}

export function numeroPage(valeur: string | string[] | undefined): number {
  return Math.max(1, Number(premierParam(valeur)) || 1);
}

type Identite = { concours: string; filiere_libelle: string; matiere_libelle: string; annee: number };

/** Titre de partage et `<title>` : mêmes libellés que la page. */
export function titreEpreuve(ep: Identite): string {
  return `${libelleConcoursSession(ep.concours, ep.annee)} ${ep.filiere_libelle} ${ep.matiere_libelle} ${ep.annee}`;
}

/** Vue affichée d'une fiche, pour son titre et sa description. */
export type VueFiche = Onglet | "corrige_guide" | null;

const OBJET_VUE: Record<Exclude<VueFiche, null>, string> = {
  corrige: "Corrigé",
  corrige_guide: "Corrigé guidé",
  copie: "Copie IA",
  sujet: "Sujet",
  rapport: "Rapport du jury",
};

/** `<title>` d'une fiche : ce que la vue donne à lire, puis l'épreuve (« Corrigé CCINP MP Maths 1 2025 »). */
export function titreVueEpreuve(ep: Identite, vue: VueFiche): string {
  return vue ? `${OBJET_VUE[vue]} ${titreEpreuve(ep)}` : titreEpreuve(ep);
}

const DESCRIPTION_VUE: Record<Exclude<VueFiche, null>, (titre: string) => string> = {
  corrige: (t) =>
    `Corrigé complet de l'épreuve ${t}, rédigé par IA question par question à partir du sujet, du rapport du jury et du programme officiel. Lecture libre, sans compte.`,
  corrige_guide: (t) =>
    `Corrigé guidé de l'épreuve ${t} : indications graduées, solution, méthode et pièges signalés par le jury. Rédigé par IA, lecture libre.`,
  copie: (t) => `Copie rédigée par IA pour l'épreuve ${t}, avec le sujet officiel. Lecture libre, sans compte.`,
  sujet: (t) => `Sujet officiel de l'épreuve ${t}, transcrit en texte, avec le lien vers le PDF de la banque et le corrigé.`,
  rapport: (t) => `Rapport du jury de l'épreuve ${t} : attentes, erreurs fréquentes et conseils, avec le sujet et le corrigé.`,
};

export function descriptionEpreuve(ep: Identite, vue: VueFiche = null): string {
  const titre = titreEpreuve(ep);
  return vue ? DESCRIPTION_VUE[vue](titre) : `${titre}. Énoncé, rapport de jury et documents du catalogue.`;
}

/** Vue de la fiche : l'onglet, le corrigé guidé distingué du brut. */
export function vueFiche(actif: Onglet | null, mode: ModeCorrige | null): VueFiche {
  return actif === "corrige" && mode === "guide" ? "corrige_guide" : actif;
}

/**
 * Ressource pédagogique schema.org de la fiche : l'épreuve, sa banque, ses
 * documents officiels (`isBasedOn`) et l'origine IA du corrigé.
 */
export function donneesRessource(
  ep: Identite & { sujet_url?: string | null; rapport_url?: string | null },
  vue: VueFiche,
  canonical: string,
) {
  const sources = [ep.sujet_url, ep.rapport_url].filter((u): u is string => Boolean(u));
  const corrige = vue === "corrige" || vue === "corrige_guide" || vue === "copie";
  return {
    "@context": "https://schema.org",
    "@type": "LearningResource",
    name: titreVueEpreuve(ep, vue),
    description: descriptionEpreuve(ep, vue),
    url: urlAbsolue(canonical),
    inLanguage: "fr",
    isAccessibleForFree: true,
    learningResourceType: vue ? OBJET_VUE[vue] : "Épreuve de concours",
    educationalLevel: "Enseignement supérieur",
    about: [ep.matiere_libelle, `${libelleConcoursSession(ep.concours, ep.annee)} ${ep.filiere_libelle}`],
    temporalCoverage: String(ep.annee),
    ...(sources.length ? { isBasedOn: sources } : {}),
    ...(corrige ? { creativeWorkStatus: "Rédigé par IA, à relire" } : {}),
    publisher: { "@type": "Organization", name: MARQUE, url: SITE_URL },
  };
}

/** Choix du corrigé publié : mode demandé (`?mode=`) et corrigés présents. */
export type ModesFiche = { demande: string | undefined; publies: Record<ModeCorrige, unknown> };

/**
 * Adresse canonique de la vue affichée. Chaque vue a la sienne : la vue par
 * défaut (corrigé, sinon copie, énoncé, rapport) a l'adresse nue, les autres
 * gardent `?doc=` (et `&mode=guide` pour le corrigé guidé quand le brut est
 * la lecture par défaut). Toutes sont indexables, corrigés compris : le texte
 * est rendu par le serveur et signale son origine IA. Seule une fiche sans
 * aucun document reste hors index.
 */
export function referencementEpreuve(
  slug: string,
  demande: string | undefined,
  dispo: Record<Onglet, boolean>,
  modes?: ModesFiche,
): { noindex: boolean; canonical: string; actif: Onglet | null } {
  const base = `/epreuves/${slug}`;
  const actif = ongletActif(demande, dispo);
  if (!actif) return { noindex: true, canonical: base, actif };
  if (actif === "corrige" && modes) {
    const choisi = modeCorrige(modes.demande, modes.publies);
    if (choisi && choisi !== modeCorrige(undefined, modes.publies)) {
      return { noindex: false, canonical: hrefModeCorrige(slug, choisi), actif };
    }
  }
  const canonical = actif === ongletActif(undefined, dispo) ? base : `${base}?doc=${actif}`;
  return { noindex: false, canonical, actif };
}

/** Adresses du plan du site pour une fiche : l'adresse nue, plus le corrigé guidé s'il n'est pas la vue par défaut. */
export function cheminsSitemap(
  f: Pick<FicheInstantane, "slug" | "sujet" | "rapport" | "corrige_brut" | "corrige_guide" | "copie_ia">,
): string[] {
  const publie = f.corrige_brut || f.corrige_guide;
  if (!publie && !f.copie_ia && !f.sujet && !f.rapport) return [];
  const chemins = [`/epreuves/${f.slug}`];
  if (f.corrige_brut && f.corrige_guide) chemins.push(hrefModeCorrige(f.slug, "guide"));
  return chemins;
}

export const IMAGE_ACCUEIL = "/og-image.png";

/** Visuel statique de l'accueil, fichier `public/og-image.png` (1200×630). */
export const IMAGE_ACCUEIL_META = {
  url: IMAGE_ACCUEIL,
  width: 1200,
  height: 630,
  alt: `${MARQUE}. Sujets de concours et corrigés rédigés par IA.`,
};

export function urlAbsolue(chemin: string): string {
  return new URL(chemin, SITE_URL).href;
}

export function metaPage(opts: {
  titre: string;
  titreAbsolu?: boolean;
  /** Titre Open Graph et Twitter. Défaut : le titre de page, sans le nom du site. */
  titrePartage?: string;
  description: string;
  canonical: string;
  noindex?: boolean;
  image?: { url: string; width: number; height: number; alt: string };
  /** Version Markdown de la page (`<link rel="alternate" type="text/markdown">`). */
  markdown?: string;
}): MetaPage {
  const url = urlAbsolue(opts.canonical);
  const titrePartage = opts.titrePartage ?? opts.titre;
  return {
    title: opts.titreAbsolu ? { absolute: opts.titre } : opts.titre,
    description: opts.description,
    alternates: {
      canonical: url,
      ...(opts.markdown ? { types: { "text/markdown": urlAbsolue(opts.markdown) } } : {}),
    },
    ...(opts.noindex ? { robots: { index: false, follow: true } } : {}),
    openGraph: {
      ...OG,
      title: titrePartage,
      description: opts.description,
      url,
      ...(opts.image ? { images: [opts.image] } : {}),
    },
    twitter: {
      card: "summary_large_image",
      title: titrePartage,
      description: opts.description,
      ...(opts.image ? { images: [opts.image] } : {}),
    },
  };
}

export function donneesOrganisation() {
  return {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: MARQUE,
    url: SITE_URL,
    description: DESCRIPTION_SITE,
  };
}

/** Fil d'Ariane schema.org : chaque niveau affiché, puis la page elle-même. */
export function donneesFilAriane(niveaux: readonly { nom: string; chemin: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: niveaux.map((niveau, index) => ({
      "@type": "ListItem",
      position: index + 1,
      name: niveau.nom,
      item: new URL(niveau.chemin, SITE_URL).href,
    })),
  };
}
