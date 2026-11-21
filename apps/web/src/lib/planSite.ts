import { listerEpreuves } from "./api";
import { idsPlans } from "./filtres";
import { LIENS_LEGAUX } from "./pagesLegales";
import { SITE_URL } from "./marque";
import { dispoListe, urlFiche } from "./seo";
import type { EpreuveList } from "./types";

export type UrlPlan = { loc: string; changeFrequency: string; priority: string };

const PAGES_FIXES: UrlPlan[] = [
  { loc: SITE_URL, changeFrequency: "weekly", priority: "1" },
  { loc: `${SITE_URL}/epreuves`, changeFrequency: "weekly", priority: "0.8" },
  { loc: `${SITE_URL}/methode`, changeFrequency: "monthly", priority: "0.5" },
  { loc: `${SITE_URL}/contribuer`, changeFrequency: "monthly", priority: "0.5" },
  { loc: `${SITE_URL}/soutenir`, changeFrequency: "monthly", priority: "0.5" },
  ...LIENS_LEGAUX.map((lien) => ({
    loc: new URL(lien.href, SITE_URL).href,
    changeFrequency: "yearly",
    priority: "0.3",
  })),
];

export function pagesFixes(): UrlPlan[] {
  return PAGES_FIXES;
}

export function urlsEpreuves(epreuves: readonly EpreuveList[]): UrlPlan[] {
  const urls: UrlPlan[] = [];
  for (const ep of epreuves) {
    const chemin = urlFiche(ep.slug, dispoListe(ep));
    if (!chemin) continue;
    urls.push({
      loc: new URL(chemin, SITE_URL).href,
      changeFrequency: "monthly",
      priority: "0.7",
    });
  }
  return urls;
}

export function nombreFichiers(count: number, taille: number): number {
  const examens = idsPlans(count, taille).length;
  if (pagesFixes().length === 0) return examens;
  return Math.max(examens, 1);
}

export async function nombrePlans(): Promise<number> {
  try {
    const premiere = await listerEpreuves();
    const taille = premiere.results.length || premiere.count || 1;
    return nombreFichiers(premiere.count, taille);
  } catch {
    return nombreFichiers(0, 1);
  }
}

export async function urlsDuPlan(id: number): Promise<UrlPlan[] | null> {
  const nombre = await nombrePlans();
  if (!Number.isInteger(id) || id < 0 || id >= nombre) return null;
  const fixes = id === 0 ? pagesFixes() : [];
  try {
    const data = await listerEpreuves({ page: id + 1 });
    return [...fixes, ...urlsEpreuves(data.results)];
  } catch {
    return fixes;
  }
}

export function echapperXml(valeur: string): string {
  return valeur
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function xmlUrlset(urls: readonly UrlPlan[]): string {
  const lignes = urls.map(
    (url) =>
      `<url><loc>${echapperXml(url.loc)}</loc><changefreq>${url.changeFrequency}</changefreq><priority>${url.priority}</priority></url>`,
  );
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${lignes.join("\n")}\n</urlset>\n`;
}

export function xmlIndex(nombre: number): string {
  const lignes = Array.from({ length: nombre }, (_, id) => {
    const loc = new URL(`/sitemaps/${id}`, SITE_URL).href;
    return `<sitemap><loc>${echapperXml(loc)}</loc></sitemap>`;
  });
  return `<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${lignes.join("\n")}\n</sitemapindex>\n`;
}
