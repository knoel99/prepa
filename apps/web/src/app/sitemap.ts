import type { MetadataRoute } from "next";

import { lireInstantane } from "@/lib/instantane";
import { SITE_URL } from "@/lib/marque";
import { LIENS_LEGAUX } from "@/lib/pagesLegales";
import { ongletsFiche } from "@/lib/recherche";
import { urlFiche } from "@/lib/seo";

// Régénéré au plus chaque minute, comme les données du catalogue. ponytail : prérendu au
// build sans l'API (réseau privé absent au build Render), le plan ne liste d'abord que les
// pages fixes, jusqu'à la première régénération ; passer en rendu à la demande si c'est gênant.
export const revalidate = 60;

const PAGES_FIXES: MetadataRoute.Sitemap = [
  { url: SITE_URL, changeFrequency: "weekly", priority: 1 },
  { url: `${SITE_URL}/epreuves`, changeFrequency: "weekly", priority: 0.8 },
  { url: `${SITE_URL}/methode`, changeFrequency: "monthly", priority: 0.5 },
  { url: `${SITE_URL}/contribuer`, changeFrequency: "monthly", priority: 0.5 },
  { url: `${SITE_URL}/soutenir`, changeFrequency: "monthly", priority: 0.5 },
  ...LIENS_LEGAUX.map((lien) => ({
    url: new URL(lien.href, SITE_URL).href,
    changeFrequency: "yearly" as const,
    priority: 0.3,
  })),
];

/** Pages fixes, puis l'adresse indexable de chaque fiche de l'instantané ; l'API muette n'en retire que les fiches. */
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const fiches = (await lireInstantane()) ?? [];
  return [
    ...PAGES_FIXES,
    ...fiches.flatMap((f) => {
      const chemin = urlFiche(f.slug, ongletsFiche(f));
      return chemin ? [{ url: new URL(chemin, SITE_URL).href, changeFrequency: "monthly" as const, priority: 0.7 }] : [];
    }),
  ];
}
