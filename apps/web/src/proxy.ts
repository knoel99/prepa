import { NextRequest, NextResponse } from "next/server";

import { cleClient } from "@/lib/mcp/limite";
import { cibleApi } from "@/lib/origineApi";
import { poserSecretFront } from "@/lib/secretFront";
import { estVoieVueApi } from "@/lib/vues";

/**
 * `skipTrailingSlashRedirect` est global : Next ne retire plus le slash tout seul.
 * Hors `/api`, on refait le 308 historique (trailingSlash false).
 * Sous `/api`, on réécrit vers Django en gardant le chemin reçu, slash compris.
 * Un rewrite `next.config` (`/api/:path*`) perd ce slash : `:path*` ne le capture
 * pas, Django répond 301, et le 308 de Next referme la boucle.
 * `/api/auth` reste fermé : les jetons ne sortent pas vers le navigateur.
 * Pour `/api/catalog`, l'en-tête part avec la requête réécrite, pas dans la réponse.
 * L'adresse du visiteur l'accompagne (`X-Bellecopie-Client`) : Django compte la
 * lecture par visiteur, pas pour tout le site derrière l'unique IP du BFF.
 */
const ENTETE_CLIENT = "x-bellecopie-client";

function estAuth(pathname: string): boolean {
  return pathname === "/api/auth" || pathname.startsWith("/api/auth/");
}

function estCatalogue(pathname: string): boolean {
  return pathname === "/api/catalog" || pathname.startsWith("/api/catalog/");
}

function estApi(pathname: string): boolean {
  return pathname === "/api" || pathname.startsWith("/api/");
}

function retirerTransmises(entetes: Headers) {
  // Sans X-Forwarded-For, Django traite l'appel comme le réseau privé
  // et remplace l'hôte interne, absent de ALLOWED_HOSTS.
  entetes.delete("x-forwarded-for");
  entetes.delete("x-forwarded-host");
  entetes.delete("x-forwarded-proto");
  entetes.delete("forwarded");
}

/** Chemin tel que Django le verra : gunicorn décode `PATH_INFO` (`%2F` → `/`). */
function cheminDecode(pathname: string): string | null {
  try {
    return decodeURIComponent(pathname);
  } catch {
    return null;
  }
}

export function proxy(request: NextRequest) {
  const { pathname, search } = request.nextUrl;
  const decode = cheminDecode(pathname);

  // Le compteur de vues passe par `/vues/<slug>` (cookie, robots, débit) :
  // le navigateur ne poste pas d'identifiant de son choix à Django.
  const fermee = decode === null ? estApi(pathname) : estAuth(decode) || estVoieVueApi(decode);
  if (fermee) {
    return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
  }

  if (estApi(pathname)) {
    const destination = cibleApi(`${pathname}${search}`);
    const entetes = new Headers(request.headers);
    const client = cleClient(request.headers);
    retirerTransmises(entetes);
    entetes.delete(ENTETE_CLIENT);
    if (estCatalogue(pathname)) {
      poserSecretFront(entetes);
      entetes.set(ENTETE_CLIENT, client);
    }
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
