import { NextRequest, NextResponse } from "next/server";

import { poserSecretFront } from "@/lib/secretFront";

/**
 * Le rewrite `/api/:path*` (next.config) part avant la route dynamique.
 * On ferme donc `/api/auth` ici : les jetons ne sortent pas vers le navigateur.
 * Pour `/api/catalog`, l'en-tête part avec la requête réécrite vers Django
 * (`request.headers`), pas dans la réponse vue par le navigateur.
 */
export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl;
  if (pathname === "/api/auth" || pathname.startsWith("/api/auth/")) {
    return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
  }
  const entetes = new Headers(request.headers);
  poserSecretFront(entetes);
  return NextResponse.next({ request: { headers: entetes } });
}

export const config = {
  matcher: ["/api/auth", "/api/auth/:path*", "/api/catalog", "/api/catalog/:path*"],
};
