import type { Metadata } from "next";
import { libelleBanque } from "./banques.ts";
import { ongletActif, type Onglet } from "./onglets.ts";
import { MARQUE, SITE_URL } from "./marque.ts";

export { SITE_URL };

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
  return `${libelleBanque(ep.concours)} ${ep.filiere_libelle} ${ep.matiere_libelle} ${ep.annee}`;
}

export function descriptionEpreuve(ep: Identite): string {
  return `${titreEpreuve(ep)}. Énoncé, rapport de jury et documents du catalogue.`;
}

/**
 * URL indexable de l'épreuve. Le corrigé n'y figure pas : s'il est l'onglet
 * par défaut, la fiche canonique est l'énoncé, le rapport ou la copie IA.
 */
export function urlFiche(slug: string, dispo: Record<Onglet, boolean>): string | null {
  const defaut = ongletActif(undefined, dispo);
  if (defaut && defaut !== "corrige") return `/epreuves/${slug}`;
  for (const id of ["sujet", "rapport", "copie"] as const) {
    if (dispo[id]) return `/epreuves/${slug}?doc=${id}`;
  }
  return null;
}

export function cheminCourant(
  slug: string,
  demande: string | undefined,
  actif: Onglet | null,
): string {
  if (demande && actif && demande === actif) return `/epreuves/${slug}?doc=${actif}`;
  return `/epreuves/${slug}`;
}

export function referencementEpreuve(
  slug: string,
  demande: string | undefined,
  dispo: Record<Onglet, boolean>,
): { noindex: boolean; canonical: string; actif: Onglet | null } {
  const actif = ongletActif(demande, dispo);
  const fiche = urlFiche(slug, dispo);
  const noindex = actif === "corrige" || fiche === null;
  const canonical = noindex || !fiche ? cheminCourant(slug, demande, actif) : fiche;
  return { noindex, canonical, actif };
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
}): Metadata {
  const url = urlAbsolue(opts.canonical);
  const titrePartage = opts.titrePartage ?? opts.titre;
  return {
    title: opts.titreAbsolu ? { absolute: opts.titre } : opts.titre,
    description: opts.description,
    alternates: { canonical: url },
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
