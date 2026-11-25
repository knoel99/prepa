import type { MetadataRoute } from "next";
import { VARIANTES_NON_INDEXEES } from "@/lib/robots";
import { SITE_URL } from "@/lib/seo";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: ["/api/", "/admin", "/healthz", ...VARIANTES_NON_INDEXEES],
    },
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
