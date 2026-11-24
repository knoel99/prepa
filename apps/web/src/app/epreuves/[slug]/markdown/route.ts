import { ApiException, detailEpreuve, lireTexte } from "@/lib/api";
import { markdownFiche } from "@/lib/markdownFiche";
import { slugValide } from "@/lib/slug";

// Version Markdown d'une fiche, servie aussi à `/epreuves/<slug>.md` (relais du proxy).
// L'en-tête `Link` désigne la page HTML comme canonique : seule elle est proposée à l'index.
export async function GET(requete: Request, { params }: { params: Promise<{ slug: string }> }): Promise<Response> {
  const { slug } = await params;
  const texte = (corps: string, status: number) =>
    new Response(corps, { status, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  if (!slugValide(slug)) return texte("Épreuve introuvable.\n", 404);
  try {
    const mode = new URL(requete.url).searchParams.get("mode") ?? undefined;
    const corps = await markdownFiche({ detail: detailEpreuve, texte: lireTexte }, slug, mode);
    return new Response(corps, {
      headers: {
        "Content-Type": "text/markdown; charset=utf-8",
        "Cache-Control": "public, s-maxage=300, stale-while-revalidate=86400",
        Link: `<${new URL(`/epreuves/${slug}`, requete.url).href}>; rel="canonical"`,
      },
    });
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) return texte("Épreuve introuvable.\n", 404);
    return texte("Catalogue momentanément indisponible.\n", 503);
  }
}
