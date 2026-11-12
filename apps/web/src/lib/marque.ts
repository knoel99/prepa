/**
 * Marque affichée et domaine canonique du site. Changer la graphie ici suffit :
 * titres, métadonnées, Open Graph, JSON-LD, sitemap et robots en dérivent.
 * Les identifiants techniques (`bellecopie`, `BELLECOPIE_*`, cookies) ne bougent pas.
 */
export const MARQUE = "Sujets et corrigés.ai";

/** Origine canonique, sans slash final. */
export const SITE_URL = "https://sujet-corriges.ai";

/** Serveur MCP public du catalogue (lecture seule, sans compte), cf. `app/mcp/route.ts`. */
export const MCP_URL = `${SITE_URL}/mcp`;

/** Anciens domaines : redirigés en 301 vers SITE_URL (voir `redirectionsDomaine`). */
export const DOMAINES_HISTORIQUES = ["labellecopie.fr", "www.labellecopie.fr"] as const;

/**
 * Chemins jamais redirigés depuis un ancien domaine : l'API (relais du
 * catalogue), la sonde Render et les ressources de build.
 * `(?!…)` est évalué sur le chemin sans le slash initial.
 */
const EXCLUS = "(?!api(?:/|$)|healthz(?:/|$)|_next/)";

/** Redirections Next (`next.config.ts`) : 301, chemin et query conservés. */
export function redirectionsDomaine() {
  return DOMAINES_HISTORIQUES.flatMap((hote) => [
    {
      source: "/",
      has: [{ type: "host" as const, value: hote }],
      destination: `${SITE_URL}/`,
      statusCode: 301 as const,
    },
    {
      source: `/:chemin(${EXCLUS}.+)`,
      has: [{ type: "host" as const, value: hote }],
      destination: `${SITE_URL}/:chemin`,
      statusCode: 301 as const,
    },
  ]);
}

/**
 * Adresse d'envoi des e-mails : reste sur l'ancien domaine, le seul dont
 * l'envoi est configuré. Seul le nom affiché (MARQUE) a changé.
 */
export const ADRESSE_EXPEDITEUR = "ne-pas-repondre@labellecopie.fr";

/**
 * Dépôt GitHub public des corrigés, annoncé sur /contribuer. Tant que
 * `DEPOT_CORRIGES_OUVERT` est faux, la page dit « bientôt », sans lien ni licence.
 */
export const DEPOT_CORRIGES_URL = "https://github.com/knoel99/corriges-concours";
export const DEPOT_CORRIGES_OUVERT: boolean = false;
