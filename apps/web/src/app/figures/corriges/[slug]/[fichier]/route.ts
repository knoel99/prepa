import type { NextRequest } from "next/server";

import { CACHE_FIGURE, CSP_FIGURE, cheminApiFigure, figureValide } from "@/lib/figures";
import { entetesInternes, origineApi } from "@/lib/origine";
import { fetchAvecReprise } from "@/lib/reprise";

/**
 * GET /figures/corriges/<slug>/<nom>.svg — figure d'un corrigé, même origine.
 *
 * Relaie vers Django avec l'en-tête secret du front (comme le proxy de `/api/catalog`).
 * Les en-têtes de sécurité sont reposés ici, pas recopiés de l'amont :
 * un SVG ouvert dans un onglet ne doit rien exécuter.
 */

const MAX_OCTETS = 2 * 1024 * 1024;

function introuvable(): Response {
  return new Response("figure introuvable", {
    status: 404,
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });
}

async function servir(
  _request: NextRequest,
  context: { params: Promise<{ slug: string; fichier: string }> },
  avecCorps: boolean,
): Promise<Response> {
  const { slug, fichier } = await context.params;
  const nom = figureValide(slug, fichier);
  if (!nom) return introuvable();

  let amont: Response;
  try {
    amont = await fetchAvecReprise(
      `${origineApi()}${cheminApiFigure(slug, nom)}`,
      { headers: entetesInternes({ Accept: "image/svg+xml" }), redirect: "manual" },
      { tentatives: 3 },
    );
  } catch {
    return new Response("service momentanément indisponible", { status: 503, headers: { "Cache-Control": "no-store" } });
  }
  if (amont.status === 404) return introuvable();
  if (!amont.ok || !(amont.headers.get("content-type") ?? "").startsWith("image/svg+xml")) {
    return new Response("figure indisponible", { status: 502, headers: { "Cache-Control": "no-store" } });
  }
  const corps = await amont.arrayBuffer();
  if (corps.byteLength > MAX_OCTETS) {
    return new Response("figure trop lourde", { status: 502, headers: { "Cache-Control": "no-store" } });
  }
  return new Response(avecCorps ? corps : null, {
    status: 200,
    headers: {
      "Content-Type": "image/svg+xml",
      "Content-Length": String(corps.byteLength),
      "X-Content-Type-Options": "nosniff",
      "Content-Security-Policy": CSP_FIGURE,
      "Cache-Control": CACHE_FIGURE,
      "X-Robots-Tag": "noindex",
    },
  });
}

export function GET(request: NextRequest, context: { params: Promise<{ slug: string; fichier: string }> }) {
  return servir(request, context, true);
}

export function HEAD(request: NextRequest, context: { params: Promise<{ slug: string; fichier: string }> }) {
  return servir(request, context, false);
}
