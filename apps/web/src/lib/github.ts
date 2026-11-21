// Liens de contribution vers le dépôt public des corrigés. Contrat partagé avec ce
// dépôt : les modèles `erreur.yml` et `corrige.yml` de `.github/ISSUE_TEMPLATE/`
// lisent les champs `epreuve`, `lien` et `document` passés dans l'adresse.

import type { ModeCorrige } from "./corriges.ts";
import { DEPOT_CORRIGES_URL, SITE_URL } from "./marque.ts";

// Options du champ `document` de `erreur.yml`.
const DOCUMENT_DU_MODE: Record<ModeCorrige, string> = {
  brut: "Corrigé brut",
  guide: "Corrigé guidé",
};

/** Adresse absolue de la fiche, celle que le lecteur a sous les yeux. */
function lienFiche(slug: string): string {
  return `${SITE_URL}/epreuves/${slug}`;
}

// encodeURIComponent plutôt que URLSearchParams : une espace devient %20, pas « + ».
function formulaire(modele: string, champs: Record<string, string>): string {
  const requete = Object.entries({ template: modele, ...champs })
    .map(([cle, valeur]) => `${cle}=${encodeURIComponent(valeur)}`)
    .join("&");
  return `${DEPOT_CORRIGES_URL}/issues/new?${requete}`;
}

/**
 * Formulaire « Signaler une erreur », prérempli pour l'épreuve. `mode` : corrigé publié
 * affiché ; sinon (ancienne copie, sujet, rapport), le document vaut « Autre ».
 */
export function hrefSignalerErreur(slug: string, mode: ModeCorrige | null): string {
  return formulaire("erreur.yml", {
    title: `[erreur] ${slug}`,
    epreuve: slug,
    lien: lienFiche(slug),
    document: mode ? DOCUMENT_DU_MODE[mode] : "Autre",
  });
}

/** Formulaire « Proposer ou réserver un corrigé » d'une épreuve qui n'en a pas. */
export function hrefProposerCorrige(slug: string): string {
  return formulaire("corrige.yml", { title: `[corrigé] ${slug}`, epreuve: slug, lien: lienFiche(slug) });
}

/** Édition directe du fichier publié ; `dossier` vient de `historique_corrige`. */
export function hrefEditerCorrige(dossier: string, mode: ModeCorrige): string {
  return `${DEPOT_CORRIGES_URL}/edit/master/${dossier}/${mode}.md`;
}

/** Issues et pull requests qui citent l'épreuve. */
export function hrefContributions(slug: string): string {
  return `${DEPOT_CORRIGES_URL}/issues?q=${encodeURIComponent(slug)}`;
}
