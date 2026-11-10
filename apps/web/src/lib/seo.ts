import type { Metadata } from "next";
import { libelleBanque } from "./banques.ts";
import { CHEMIN_CATALOGUE } from "./filtres.ts";
import { libelleFiliere } from "./filieres.ts";
import { ongletActif, type Onglet } from "./onglets.ts";
import type { EpreuveList } from "./types.ts";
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

export function titreEpreuve(ep: {
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
}): string {
  return `${libelleBanque(ep.concours)} ${libelleFiliere(ep.filiere)} ${ep.matiere} ${ep.annee}`;
}

export function descriptionEpreuve(ep: {
  concours: string;
  filiere: string;
  matiere: string;
  annee: number;
}): string {
  return `${titreEpreuve(ep)}. Énoncé, rapport de jury et documents du catalogue.`;
}

/** Présence des onglets à partir de la liste (sans le corps des copies). */
export function dispoListe(ep: EpreuveList): Record<Onglet, boolean> {
  const copieStock = ep.has_copie_markdown || ep.has_copie_pdf;
  const enregistrees = ep.copies_commentees.length > 0;
  if (ep.has_corrige_brut || ep.has_corrige_guide) {
    // Corrigés publiés : un seul onglet « Corrigé IA », pas de copie d'origine en doublon.
    return {
      sujet: Boolean(ep.sujet_url) || ep.has_sujet_markdown || ep.has_sujet_pdf,
      rapport: Boolean(ep.rapport_url) || ep.has_rapport_markdown || ep.has_rapport_pdf,
      corrige: true,
      copie: false,
    };
  }
  const copieBase = ep.nb_copies > (ep.has_corrige ? 1 : 0);
  return {
    sujet: Boolean(ep.sujet_url) || ep.has_sujet_markdown || ep.has_sujet_pdf,
    rapport: Boolean(ep.rapport_url) || ep.has_rapport_markdown || ep.has_rapport_pdf,
    corrige: ep.has_corrige,
    copie: copieBase || enregistrees || (copieStock && !ep.has_corrige),
  };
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

export function donneesFilAriane(nom: string, chemin: string) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      {
        "@type": "ListItem",
        position: 1,
        name: TITRE_CATALOGUE,
        item: `${SITE_URL}${CHEMIN_CATALOGUE}`,
      },
      {
        "@type": "ListItem",
        position: 2,
        name: nom,
        item: new URL(chemin, SITE_URL).href,
      },
    ],
  };
}
