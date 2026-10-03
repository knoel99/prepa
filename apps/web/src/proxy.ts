import { NextResponse } from "next/server";

/**
 * Le rewrite `/api/:path*` (next.config) part avant la route dynamique.
 * On ferme donc `/api/auth` ici : les jetons ne sortent pas vers le navigateur.
 */
export function proxy() {
  return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
}

export const config = {
  matcher: ["/api/auth", "/api/auth/:path*"],
};
