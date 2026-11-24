import type { NextConfig } from "next";

import { entetesSecurite } from "./src/lib/entetesSecurite.ts";
import { CSP_FIGURE } from "./src/lib/figures.ts";
import { redirectionsDomaine } from "./src/lib/marque.ts";
import { redirectionsAncienAccueil, redirectionsRetraits, redirectionsSlugs } from "./src/lib/redirections.ts";

/** Figures SVG des corrigés et logos des banques : même CSP sans script, si on ouvre le fichier. */
const ENTETES_SANS_SCRIPT = entetesSecurite()
  .filter((entete) => entete.key !== "Content-Security-Policy")
  .concat([{ key: "Content-Security-Policy", value: CSP_FIGURE }]);

const nextConfig: NextConfig = {
  poweredByHeader: false,
  // Cache de Next (réponses `fetch` de l'API, pages statiques) sur le disque seulement
  // (`.next/cache`). En mémoire, il grossissait avec chaque fiche visitée par les robots
  // jusqu'à la limite du tas Node de l'instance starter (environ 256 Mo) : « JavaScript
  // heap out of memory » 15 à 30 min après chaque démarrage, le 24 novembre 2026, avec
  // ou sans ISR. Reproduit en local (tas limité à 256 Mo) : 430 Mo et arrêt en
  // 1 500 pages ; 282 Mo stables sur 2 400 pages avec ce réglage.
  cacheMaxMemorySize: 0,
  // `make dev` cite localhost et 127.0.0.1 : les deux doivent charger le JS de dev.
  allowedDevOrigins: ["127.0.0.1"],
  turbopack: {
    root: import.meta.dirname,
  },
  // Le 308 qui retire le slash final part avant le proxy et avant les rewrites.
  // On le coupe pour que `/api/.../` arrive intact chez Django (APPEND_SLASH).
  // `src/proxy.ts` rétablit ce 308 pour tout chemin hors `/api`.
  skipTrailingSlashRedirect: true,
  // Anciens domaines → domaine canonique, en 301 (chemin et query conservés).
  // Exclus : /api (relais du catalogue), /healthz, /_next.
  // Puis l'ancien catalogue de l'accueil, les pages retirées et les fiches renommées
  // (HEC → BCE), en 308.
  async redirects() {
    return [
      ...redirectionsDomaine(),
      ...redirectionsAncienAccueil(),
      ...redirectionsRetraits(),
      ...redirectionsSlugs(),
    ];
  },
  async headers() {
    return [
      // Next ne laisse pas une route remplacer un en-tête posé ici : les figures
      // et les logos sont exclus de la règle générale.
      { source: "/((?!figures/corriges/|logos/).*)", headers: entetesSecurite() },
      { source: "/figures/corriges/:path*", headers: ENTETES_SANS_SCRIPT },
      { source: "/logos/:path*", headers: ENTETES_SANS_SCRIPT },
    ];
  },
};

export default nextConfig;
