import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/seo";

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      userAgent: "*",
      allow: "/",
      disallow: ["/api/", "/compte", "/admin", "/healthz", "/entrainement/"],
    },
    sitemap: `${SITE_URL}/sitemap.xml`,
  };
}
