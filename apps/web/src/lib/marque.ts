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

/** Dépôt GitHub public des corrigés : contributions (`lib/github.ts`, /contribuer). */
export const DEPOT_CORRIGES_URL = "https://github.com/knoel99/corriges-concours";
