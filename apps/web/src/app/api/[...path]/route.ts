import { NextRequest, NextResponse } from "next/server";

import { NOM_COOKIE } from "@/lib/cookie";
import { origineApi } from "@/lib/origine";
import { fetchAvecReprise } from "@/lib/reprise";
import { poserSecretFront } from "@/lib/secretFront";
import { estVoieVueApi } from "@/lib/vues";

const METHODES_AVEC_CORPS = new Set(["POST", "PUT", "PATCH", "DELETE"]);

/** En-têtes à ne pas relayer tel quel entre le navigateur et Django. */
const HOP_BY_HOP = new Set([
  "connection",
  "keep-alive",
  "proxy-authenticate",
  "proxy-authorization",
  "te",
  "trailers",
  "transfer-encoding",
  "upgrade",
  "host",
]);

function retirerCookieSession(entetes: Headers) {
  const cookie = entetes.get("cookie");
  if (!cookie) return;
  const garde = cookie
    .split(";")
    .map((morceau) => morceau.trim())
    .filter((morceau) => morceau && !morceau.startsWith(`${NOM_COOKIE}=`));
  if (garde.length) entetes.set("cookie", garde.join("; "));
  else entetes.delete("cookie");
}

function nettoyerEntetes(source: Headers): Headers {
  const cible = new Headers();
  source.forEach((valeur, cle) => {
    if (HOP_BY_HOP.has(cle.toLowerCase())) return;
    // set-cookie peut être multiple ; Headers.set() ne garde qu'une valeur.
    if (cle.toLowerCase() === "set-cookie") {
      cible.append("set-cookie", valeur);
      return;
    }
    cible.set(cle, valeur);
  });
  retirerCookieSession(cible);
  return cible;
}

function entetesAmont(amont: Response): Headers {
  const cible = new Headers();
  for (const cle of amont.headers.keys()) {
    if (HOP_BY_HOP.has(cle.toLowerCase())) continue;
    if (cle.toLowerCase() === "set-cookie") {
      for (const cookie of amont.headers.getSetCookie()) {
        cible.append("set-cookie", cookie);
      }
      continue;
    }
    const valeur = amont.headers.get(cle);
    if (valeur) cible.set(cle, valeur);
  }
  cible.delete("x-bellecopie-front");
  return cible;
}

async function proxy(
  request: NextRequest,
  context: { params: Promise<{ path: string[] }> },
): Promise<NextResponse> {
  const { path } = await context.params;
  // Les jetons ne sortent pas par le proxy : le BFF les pose dans le cookie.
  if (path[0] === "auth") {
    return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
  }
  const suffixe = path.join("/");
  // Le compteur de vues passe par `/vues/<slug>` (voir `src/proxy.ts`).
  if (estVoieVueApi(`/api/${suffixe}`)) {
    return NextResponse.json({ detail: "Cette voie n'est pas publique." }, { status: 404 });
  }
  const recherche = request.nextUrl.search;
  // Repli si le proxy ne réécrit pas. Le chemin réel est `src/proxy.ts`,
  // qui garde le slash reçu. Ici les segments n'ont pas le slash final :
  // on le remet pour les vues Django qui l'exigent.
  const cible = `${origineApi()}/api/${suffixe}/${recherche}`;

  const entetesRequete = nettoyerEntetes(request.headers);
  if (path[0] === "catalog") poserSecretFront(entetesRequete);
  const init: RequestInit = {
    method: request.method,
    headers: entetesRequete,
    redirect: "manual",
  };
  if (METHODES_AVEC_CORPS.has(request.method)) {
    init.body = await request.arrayBuffer();
  }

  // GET/HEAD seulement : une écriture déjà appliquée ne se rejoue pas.
  const tentatives = request.method === "GET" || request.method === "HEAD" ? 3 : 1;
  let amont: Response;
  try {
    amont = await fetchAvecReprise(cible, init, { tentatives });
  } catch {
    return NextResponse.json(
      { detail: "Service momentanément indisponible." },
      { status: 503 },
    );
  }
  const entetes = entetesAmont(amont);

  return new NextResponse(amont.body, {
    status: amont.status,
    statusText: amont.statusText,
    headers: entetes,
  });
}

export const GET = proxy;
export const POST = proxy;
export const PUT = proxy;
export const PATCH = proxy;
export const DELETE = proxy;
export const HEAD = proxy;
export const OPTIONS = proxy;