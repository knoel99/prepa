import { cleClient, ENTETE_CLIENT } from "@/lib/client";
import { entetesInternes, origineApi } from "@/lib/origine";

/**
 * GET et HEAD /api/catalog/documents/<clé> — PDF et LaTeX du store, relayés vers Django
 * avec le secret front et la clé du visiteur. `src/proxy.ts` filtre d'abord le chemin
 * et la méthode. Une route plutôt qu'un rewrite du proxy : Next renvoie au navigateur
 * l'URL cible d'un rewrite (`x-middleware-rewrite`), soit l'hôte privé de l'API.
 */

// En-têtes propres à une connexion, et ceux que `fetch` invalide en décompressant.
const NON_RELAYES = ["connection", "keep-alive", "transfer-encoding", "content-encoding", "content-length", "x-bellecopie-front"];

async function relayer(request: Request): Promise<Response> {
  const { pathname, search } = new URL(request.url);
  const entetes = entetesInternes(request.headers);
  entetes.set(ENTETE_CLIENT, cleClient(request.headers));
  for (const nom of ["host", "connection", "content-length"]) entetes.delete(nom);
  let amont: Response;
  try {
    amont = await fetch(`${origineApi()}${pathname}${search}`, {
      method: request.method,
      headers: entetes,
      redirect: "manual",
      cache: "no-store",
      signal: AbortSignal.timeout(60_000),
    });
  } catch {
    return new Response("service momentanément indisponible", {
      status: 503,
      headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" },
    });
  }
  const sortie = new Headers(amont.headers);
  for (const nom of NON_RELAYES) sortie.delete(nom);
  return new Response(request.method === "HEAD" ? null : amont.body, { status: amont.status, headers: sortie });
}

export const GET = relayer;
export const HEAD = relayer;
