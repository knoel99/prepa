import type { MetadataRoute } from "next";
import { connection } from "next/server";
import { listerEpreuves } from "@/lib/api";
import { LIENS_LEGAUX } from "@/lib/pagesLegales";
import { dispoListe, SITE_URL, urlFiche } from "@/lib/seo";
import type { EpreuveList } from "@/lib/types";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  await connection();
  const pages: MetadataRoute.Sitemap = [
    {
      url: SITE_URL,
      changeFrequency: "weekly",
      priority: 1,
    },
    {
      url: `${SITE_URL}/epreuves`,
      changeFrequency: "weekly",
      priority: 0.8,
    },
    {
      url: `${SITE_URL}/contribuer`,
      changeFrequency: "monthly",
      priority: 0.5,
    },
    {
      url: `${SITE_URL}/soutenir`,
      changeFrequency: "monthly",
      priority: 0.5,
    },
    ...LIENS_LEGAUX.map((lien) => ({
      url: new URL(lien.href, SITE_URL).href,
      changeFrequency: "yearly" as const,
      priority: 0.3,
    })),
  ];
  try {
    for (const ep of await epreuvesPubliees()) {
      const chemin = urlFiche(ep.slug, dispoListe(ep));
      if (!chemin) continue;
      pages.push({
        url: new URL(chemin, SITE_URL).href,
        changeFrequency: "monthly",
        priority: 0.7,
      });
    }
  } catch {
    return pages;
  }
  return pages;
}

async function epreuvesPubliees(): Promise<EpreuveList[]> {
  const toutes: EpreuveList[] = [];
  let page = 1;
  for (;;) {
    const data = await listerEpreuves({ page });
    toutes.push(...data.results);
    if (data.results.length === 0 || !data.next) break;
    page += 1;
    if (page > 50) break;
  }
  return toutes;
}
