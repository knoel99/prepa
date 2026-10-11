import type { NextConfig } from "next";

import { entetesSecurite } from "./src/lib/entetesSecurite.ts";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  // `make dev` cite localhost et 127.0.0.1 : les deux doivent charger le JS de dev.
  allowedDevOrigins: ["127.0.0.1"],
  // Une copie PDF tient jusqu'à 8 Mo, comme le plafond de l'API.
  experimental: {
    serverActions: {
      bodySizeLimit: "8mb",
    },
  },
  turbopack: {
    root: import.meta.dirname,
  },
  // Le 308 qui retire le slash final part avant le proxy et avant les rewrites.
  // On le coupe pour que `/api/.../` arrive intact chez Django (APPEND_SLASH).
  // `src/proxy.ts` rétablit ce 308 pour tout chemin hors `/api`.
  skipTrailingSlashRedirect: true,
  async headers() {
    return [{ source: "/:path*", headers: entetesSecurite() }];
  },
};

export default nextConfig;
