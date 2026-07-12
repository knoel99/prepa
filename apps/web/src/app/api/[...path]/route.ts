import { NextRequest, NextResponse } from "next/server";

const API_ORIGIN = process.env.API_ORIGIN ?? "http://127.0.0.1:8000";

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
  return cible;
}

async function proxy(
  request: NextRequest,
  context: { params: Promise<{ path: string[] }> },
): Promise<NextResponse> {
  const { path } = await context.params;
  const suffixe = path.join("/");
  const recherche = request.nextUrl.search;
  // Django (APPEND_SLASH) exige le slash final ; on le force ici pour éviter
  // la boucle 301 quand Next retire le slash en amont.
  const cible = `${API_ORIGIN}/api/${suffixe}/${recherche}`;

  const init: RequestInit = {
    method: request.method,
    headers: nettoyerEntetes(request.headers),
    redirect: "manual",
  };
  if (METHODES_AVEC_CORPS.has(request.method)) {
    init.body = await request.arrayBuffer();
  }

  const amont = await fetch(cible, init);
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