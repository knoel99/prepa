import { NextRequest, NextResponse } from "next/server";

import { cleClient } from "@/lib/mcp/limite";
import { cibleApi } from "@/lib/origineApi";
import { poserSecretFront } from "@/lib/secretFront";

/**
 * `skipTrailingSlashRedirect` est global : Next ne retire plus le slash tout seul.
 * Hors `/api`, on refait le 308 historique (trailingSlash false).
 * Sous `/api`, seul le catalogue est relayé (PDF des documents, facettes du panneau
 * Filtres), et seulement en lecture (GET, HEAD) : le navigateur n'a rien à y écrire,
 * et une voie d'écriture de Django ne doit pas recevoir le secret front.
 * On réécrit vers Django en gardant le chemin reçu, slash compris.
 * Un rewrite `next.config` (`/api/:path*`) perd ce slash : `:path*` ne le capture
 * pas, Django répond 301, et le 308 de Next referme la boucle.
 * Le secret front part avec la requête réécrite, pas dans la réponse.
 * L'adresse du visiteur l'accompagne (`X-Bellecopie-Client`) : Django limite la
 * lecture par visiteur, pas pour tout le site derrière l'unique IP du BFF.
 * Le test porte sur le chemin brut : `%2F` ou `%61` ne sortent pas du préfixe.
 */
const ENTETE_CLIENT = "x-bellecopie-client";

function sous(pathname: string, prefixe: string): boolean {
  return pathname === prefixe || pathname.startsWith(`${prefixe}/`);
}

export function proxy(request: NextRequest) {
  const { pathname, search } = request.nextUrl;

  if (sous(pathname, "/api")) {
    if (!sous(pathname, "/api/catalog")) {
      return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
    }
    if (request.method !== "GET" && request.method !== "HEAD") {
      return NextResponse.json(
        { detail: "Le catalogue est en lecture seule." },
        { status: 405, headers: { Allow: "GET, HEAD" } },
      );
    }
    const entetes = new Headers(request.headers);
    const client = cleClient(request.headers);
    // Sans X-Forwarded-For, Django traite l'appel comme le réseau privé
    // et remplace l'hôte interne, absent de ALLOWED_HOSTS.
    for (const nom of ["x-forwarded-for", "x-forwarded-host", "x-forwarded-proto", "forwarded"]) {
      entetes.delete(nom);
    }
    poserSecretFront(entetes);
    entetes.set(ENTETE_CLIENT, client);
    const destination = cibleApi(`${pathname}${search}`);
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
