import { NextRequest, NextResponse } from "next/server";

import { cleCatalogue, cleFiche, SEGMENTS_RESERVES } from "@/lib/cleVue";

/**
 * `skipTrailingSlashRedirect` est global : Next ne retire plus le slash tout seul.
 * Hors `/api`, on refait le 308 historique (trailingSlash false).
 * Sous `/api`, seuls les fichiers du store sont relayés (`/api/catalog/documents/…` :
 * PDF, LaTeX, Markdown des liens « Ouvrir »), et seulement en lecture (GET, HEAD).
 * Le navigateur ne lit rien d'autre : liste, facettes et compte viennent de
 * l'instantané, filtré côté serveur Next. Une voie d'écriture de Django ne doit
 * jamais recevoir le secret front.
 * La route `app/api/catalog/documents/[...cle]` relaie ensuite vers Django en gardant
 * le chemin reçu, slash compris (un rewrite `next.config` le perdrait, et un rewrite
 * du proxy montrerait l'hôte privé dans `x-middleware-rewrite`). Le secret front part
 * avec la requête relayée, pas dans la réponse, avec l'adresse du visiteur
 * (`X-Bellecopie-Client`) : Django limite la lecture par visiteur.
 * Le test porte sur le chemin brut : `%2F` ou `%61` ne sortent pas du préfixe.
 */
const PREFIXE_DOCUMENTS = "/api/catalog/documents";

/** `/epreuves/<slug>.md` : version Markdown de la fiche, servie par `app/epreuves/[slug]/markdown`. */
const FICHE_MARKDOWN = /^\/epreuves\/([^/]+)\.md$/;

/** `/epreuves/<slug>` : fiche, servie en ISR par `app/epreuves/[slug]/vue/[cle]`. */
const FICHE = /^\/epreuves\/([^/]+)$/;

/**
 * Fiche et catalogue en ISR (`lib/cleVue.ts`) : les paramètres utiles passent dans
 * le chemin, la page ne lit plus `searchParams` et Next la garde en cache. L'adresse
 * du navigateur ne change pas ; le reste de la query (`_rsc`…) suit la réécriture.
 */
function reecritureIsr(request: NextRequest): NextResponse | null {
  const { pathname, searchParams } = request.nextUrl;
  let chemin: string | null = null;
  if (pathname === "/epreuves") {
    const cle = cleCatalogue(searchParams);
    if (cle) chemin = `/epreuves/liste/${cle}`;
  } else {
    const fiche = FICHE.exec(pathname);
    if (fiche && !SEGMENTS_RESERVES.has(fiche[1]!)) chemin = `/epreuves/${fiche[1]}/vue/${cleFiche(searchParams)}`;
  }
  if (!chemin) return null;
  const cible = new URL(request.url);
  cible.pathname = chemin;
  return NextResponse.rewrite(cible);
}

function sous(pathname: string, prefixe: string): boolean {
  return pathname === prefixe || pathname.startsWith(`${prefixe}/`);
}

export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl;

  if (sous(pathname, "/api")) {
    if (!pathname.startsWith(`${PREFIXE_DOCUMENTS}/`)) {
      return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
    }
    if (request.method !== "GET" && request.method !== "HEAD") {
      return NextResponse.json(
        { detail: "Le catalogue est en lecture seule." },
        { status: 405, headers: { Allow: "GET, HEAD" } },
      );
    }
    // Relais par la route `app/api/catalog/documents/[...cle]` (secret posé côté serveur).
    return NextResponse.next();
  }

  const markdown = FICHE_MARKDOWN.exec(pathname);
  if (markdown) {
    const cible = new URL(request.url);
    cible.pathname = `/epreuves/${markdown[1]}/markdown`;
    return NextResponse.rewrite(cible);
  }

  const isr = reecritureIsr(request);
  if (isr) return isr;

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
