import { NextRequest, NextResponse } from "next/server";

import { origineApi } from "@/lib/origine";
import { poserSecretFront } from "@/lib/secretFront";

/**
 * `skipTrailingSlashRedirect` est global : Next ne retire plus le slash tout seul.
 * Hors `/api`, on refait le 308 historique (trailingSlash false).
 * Sous `/api`, on réécrit vers Django en gardant le chemin reçu, slash compris.
 * Un rewrite `next.config` (`/api/:path*`) perd ce slash : `:path*` ne le capture
 * pas, Django répond 301, et le 308 de Next referme la boucle.
 * `/api/auth` reste fermé : les jetons ne sortent pas vers le navigateur.
 * Pour `/api/catalog`, l'en-tête part avec la requête réécrite, pas dans la réponse.
 */
function estAuth(pathname: string): boolean {
  return pathname === "/api/auth" || pathname.startsWith("/api/auth/");
}

function estCatalogue(pathname: string): boolean {
  return pathname === "/api/catalog" || pathname.startsWith("/api/catalog/");
}

function estApi(pathname: string): boolean {
  return pathname === "/api" || pathname.startsWith("/api/");
}

export function proxy(request: NextRequest) {
  const { pathname, search } = request.nextUrl;

  if (estAuth(pathname)) {
    return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
  }

  if (estApi(pathname)) {
    const destination = new URL(`${pathname}${search}`, origineApi());
    if (!estCatalogue(pathname)) {
      return NextResponse.rewrite(destination);
    }
    const entetes = new Headers(request.headers);
    poserSecretFront(entetes);
    return NextResponse.rewrite(destination, { request: { headers: entetes } });
  }

  if (pathname.length > 1 && pathname.endsWith("/")) {
    // `nextUrl.clone()` garde le drapeau « slash final » et le remet dans Location.
    const cible = new URL(request.url);
    cible.pathname = pathname.slice(0, -1);
    return NextResponse.redirect(cible, 308);
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/((?!_next/static|_next/image).*)"],
};
