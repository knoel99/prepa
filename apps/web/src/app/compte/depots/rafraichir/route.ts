import { NextResponse } from "next/server";

import { retourDepotSur } from "@/lib/depots";
import { jetonAcces } from "@/lib/session";

export const dynamic = "force-dynamic";

/** Renouvelle le jeton (cookie) puis revient sur la page de dépôt.

Un composant serveur ne peut pas réécrire le cookie. Ce passage le fait.
*/
export async function GET(request: Request) {
  const url = new URL(request.url);
  const puis = retourDepotSur(url.searchParams.get("puis") ?? "/compte/depots");
  const access = await jetonAcces();
  if (!access) {
    return NextResponse.redirect(new URL("/compte/connexion", request.url));
  }
  return NextResponse.redirect(new URL(puis, request.url));
}
