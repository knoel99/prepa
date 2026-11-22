export const LIENS_LEGAUX = [
  { href: "/mentions-legales", libelle: "Mentions légales" },
  { href: "/confidentialite", libelle: "Confidentialité" },
] as const;

/** Éditeur non professionnel : identité confiée à l'hébergeur, rien de personnel publié (LCEN). */
export const EDITEUR =
  "Éditeur non professionnel, dont l'identité est communiquée à l'hébergeur (article 6-III-2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique, LCEN).";

/** Hébergeurs : adresse de Render non vérifiable en ligne, d'où le seul site. */
export const HEBERGEURS = [
  {
    nom: "Render Services, Inc.",
    url: "https://render.com",
    role: "Hébergement du site web et de l'API (région Francfort).",
  },
  {
    nom: "Cloudflare, Inc.",
    url: "https://www.cloudflare.com",
    role: "Stockage des documents (R2) et réseau de diffusion.",
  },
] as const;
