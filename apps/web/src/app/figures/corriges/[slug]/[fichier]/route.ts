import { CACHE_FIGURE, cheminApiFigure, figureValide } from "@/lib/figures";
import { entetesInternes, origineApi } from "@/lib/origine";
import { fetchAvecReprise } from "@/lib/reprise";

/**
 * GET /figures/corriges/<slug>/<nom>.svg — figure d'un corrigé, même origine.
 *
 * Relaie vers Django avec l'en-tête secret du front (comme le proxy de `/api/catalog`).
 * CSP sans script et `nosniff` viennent de `next.config.ts` (règle `/figures/corriges`) :
 * un SVG ouvert dans un onglet ne doit rien exécuter. Next sert HEAD à partir de GET.
 */

const MAX_OCTETS = 2 * 1024 * 1024;

const sansCache = (message: string, status: number) =>
  new Response(message, { status, headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" } });

export async function GET(
  _request: Request,
  context: { params: Promise<{ slug: string; fichier: string }> },
): Promise<Response> {
  const { slug, fichier } = await context.params;
  const nom = figureValide(slug, fichier);
  if (!nom) return sansCache("figure introuvable", 404);

  let amont: Response;
  try {
    amont = await fetchAvecReprise(
      `${origineApi()}${cheminApiFigure(slug, nom)}`,
      { headers: entetesInternes({ Accept: "image/svg+xml" }), redirect: "manual" },
      { tentatives: 3 },
    );
  } catch {
    return sansCache("service momentanément indisponible", 503);
  }
  if (amont.status === 404) return sansCache("figure introuvable", 404);
  if (!amont.ok || !(amont.headers.get("content-type") ?? "").startsWith("image/svg+xml")) {
    return sansCache("figure indisponible", 502);
  }
  const corps = await amont.arrayBuffer();
  if (corps.byteLength > MAX_OCTETS) return sansCache("figure trop lourde", 502);
  return new Response(corps, {
    headers: { "Content-Type": "image/svg+xml", "Cache-Control": CACHE_FIGURE, "X-Robots-Tag": "noindex" },
  });
}
