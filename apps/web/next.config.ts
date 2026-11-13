import type { NextConfig } from "next";

import { entetesSecurite } from "./src/lib/entetesSecurite.ts";
import { CSP_FIGURE } from "./src/lib/figures.ts";
import { redirectionsDomaine } from "./src/lib/marque.ts";
import { redirectionsRetraits, redirectionsSlugs } from "./src/lib/redirections.ts";

const nextConfig: NextConfig = {
  poweredByHeader: false,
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
  // Puis les pages retirées (abonnement, entraînement, CGV, dépôts) et les fiches
  // renommées (HEC → BCE), en 308.
  async redirects() {
    return [...redirectionsDomaine(), ...redirectionsRetraits(), ...redirectionsSlugs()];
  },
  async headers() {
    return [
      // Tout sauf les figures SVG des corrigés : leur CSP est plus stricte, et Next
      // ne laisse pas une route remplacer un en-tête posé ici.
      { source: "/((?!figures/corriges/|logos/).*)", headers: entetesSecurite() },
      {
        source: "/figures/corriges/:path*",
        headers: entetesSecurite()
          .filter((entete) => !entete.key.startsWith("Content-Security-Policy"))
          .concat([{ key: "Content-Security-Policy", value: CSP_FIGURE }]),
      },
      // Logos des banques (`lib/logos.ts`) : fichiers téléchargés, servis en <img>.
      // Même CSP sans script que les figures si on ouvre un SVG directement.
      {
        source: "/logos/:path*",
        headers: entetesSecurite()
          .filter((entete) => !entete.key.startsWith("Content-Security-Policy"))
          .concat([{ key: "Content-Security-Policy", value: CSP_FIGURE }]),
      },
    ];
  },
};

export default nextConfig;
