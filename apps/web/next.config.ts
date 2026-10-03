import type { NextConfig } from "next";

const apiOrigin = process.env.API_ORIGIN ?? "http://127.0.0.1:8000";

const nextConfig: NextConfig = {
  // `make dev` cite localhost et 127.0.0.1 : les deux doivent charger le JS de dev.
  allowedDevOrigins: ["127.0.0.1"],
  turbopack: {
    root: import.meta.dirname,
  },
  async rewrites() {
    return [
      {
        // `src/proxy.ts` pose X-Bellecopie-Front sur /api/catalog avant ce rewrite.
        source: "/api/:path*",
        destination: `${apiOrigin}/api/:path*`,
      },
    ];
  },
};

export default nextConfig;