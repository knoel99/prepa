import { traiterBalise } from "@/lib/balise";
import { origineApi } from "@/lib/origineApi";
import { poserSecretFront } from "@/lib/secretFront";

// Balise du compteur de vues : jamais en cache, jamais au rendu d'une page.
export const dynamic = "force-dynamic";

async function relais(slug: string, visiteur: string, userAgent: string): Promise<Response> {
  const entetes = new Headers({ "Content-Type": "application/json", "User-Agent": userAgent });
  poserSecretFront(entetes);
  return fetch(`${origineApi()}/api/catalog/epreuves/${encodeURIComponent(slug)}/vue/`, {
    method: "POST",
    headers: entetes,
    body: JSON.stringify({ visiteur }),
    cache: "no-store",
    signal: AbortSignal.timeout(5_000),
  });
}

export async function POST(
  requete: Request,
  { params }: { params: Promise<{ slug: string }> },
): Promise<Response> {
  const { slug } = await params;
  return traiterBalise(requete, slug, {
    relais,
    securise: process.env.NODE_ENV === "production",
  });
}

export function GET(): Response {
  return new Response(null, { status: 405, headers: { Allow: "POST" } });
}
