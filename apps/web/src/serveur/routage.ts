/**
 * Routage amont : filtrage strict de `/api`, redirections 301 d'anciens domaines,
 * redirections 308 (slash final, ancien accueil, pages retirées, slugs renommés),
 * réécriture `.md` et en-têtes de sécurité (avec CSP stricte sur figures et logos).
 */
import { entetesSecurite, type EnteteHttp } from "../lib/entetesSecurite.ts";
import { CSP_FIGURE } from "../lib/figures.ts";
import { DOMAINES_HISTORIQUES, SITE_URL } from "../lib/marque.ts";
import { CLES_ANCIEN_ACCUEIL, SLUGS_RENOMMES } from "../lib/redirections.ts";

export const PREFIXE_DOCUMENTS = "/api/catalog/documents";

const ENTETES_GENERAUX: readonly EnteteHttp[] = entetesSecurite();
const ENTETES_SANS_SCRIPT: readonly EnteteHttp[] = entetesSecurite()
  .filter((e) => e.key !== "Content-Security-Policy")
  .concat([{ key: "Content-Security-Policy", value: CSP_FIGURE }]);

export function entetesSecuritePour(pathname: string): readonly EnteteHttp[] {
  if (pathname.startsWith("/figures/corriges/") || pathname.startsWith("/logos/")) {
    return ENTETES_SANS_SCRIPT;
  }
  return ENTETES_GENERAUX;
}

function sous(pathname: string, prefixe: string): boolean {
  return pathname === prefixe || pathname.startsWith(`${prefixe}/`);
}

export type DecisionApi =
  | { action: "relayer" }
  | { action: "refuser"; status: 404 | 405; body: { detail: string }; allow?: string };

/**
 * Contrôle strict sur le chemin brut `/api…` (avant décodage : `%2F` / `%61` ne
 * passent jamais). Seul `GET`/`HEAD` `/api/catalog/documents/...` est relayé.
 */
export function verifierAccesApi(pathnameBrut: string, method: string): DecisionApi | null {
  if (!sous(pathnameBrut, "/api")) return null;
  if (!pathnameBrut.startsWith(`${PREFIXE_DOCUMENTS}/`)) {
    return { action: "refuser", status: 404, body: { detail: "Cette voie n'est pas publique." } };
  }
  if (method !== "GET" && method !== "HEAD") {
    return {
      action: "refuser",
      status: 405,
      body: { detail: "Le catalogue est en lecture seule." },
      allow: "GET, HEAD",
    };
  }
  return { action: "relayer" };
}

const HOTES_HISTORIQUES = new Set<string>(DOMAINES_HISTORIQUES);
const CLES_FILTRES_ACCUEIL = new Set<string>(CLES_ANCIEN_ACCUEIL);
const EXCLUS_DOMAINE = /^\/(?:api(?:\/|$)|healthz(?:\/|$)|_next\/)/;

export type Redirection = { status: 301 | 308; location: string };

/**
 * Évalue les redirections permanentes dans le même ordre que l'ancienne configuration :
 * 1. anciens domaines (301) ;
 * 2. suppression du slash final hors `/` et `/api` (308) ;
 * 3. ancien catalogue sur `/` avec paramètre de filtre (308) ;
 * 4. pages retirées (308) ;
 * 5. fiches renommées HEC → BCE et doublons (308).
 */
export function evaluerRedirection(
  hostBrut: string | undefined,
  pathnameBrut: string,
  search: string,
): Redirection | null {
  const hote = (hostBrut ?? "").split(",")[0]!.trim().toLowerCase().replace(/:\d+$/, "");
  if (hote && HOTES_HISTORIQUES.has(hote) && !EXCLUS_DOMAINE.test(pathnameBrut)) {
    return { status: 301, location: `${SITE_URL}${pathnameBrut}${search}` };
  }

  if (!sous(pathnameBrut, "/api") && pathnameBrut.length > 1 && pathnameBrut.endsWith("/")) {
    return { status: 308, location: `${pathnameBrut.slice(0, -1)}${search}` };
  }

  if (pathnameBrut === "/" && search.length > 1) {
    const sp = new URLSearchParams(search.slice(1));
    for (const cle of sp.keys()) {
      if (CLES_FILTRES_ACCUEIL.has(cle)) {
        return { status: 308, location: `/epreuves${search}` };
      }
    }
  }

  if (pathnameBrut === "/tarifs" || sous(pathnameBrut, "/abonnement")) {
    return { status: 308, location: `/soutenir${search}` };
  }
  if (sous(pathnameBrut, "/entrainement")) {
    return { status: 308, location: `/epreuves${search}` };
  }
  if (pathnameBrut === "/cgv") {
    return { status: 308, location: `/mentions-legales${search}` };
  }
  if (sous(pathnameBrut, "/compte")) {
    return { status: 308, location: `/contribuer${search}` };
  }

  if (pathnameBrut.startsWith("/epreuves/")) {
    const reste = pathnameBrut.slice("/epreuves/".length);
    const sep = reste.indexOf("/");
    const seg = sep === -1 ? reste : reste.slice(0, sep);
    const suite = sep === -1 ? "" : reste.slice(sep);
    const estMd = sep === -1 && seg.endsWith(".md");
    const slugCle = estMd ? seg.slice(0, -3) : seg;
    const nouveau = SLUGS_RENOMMES[slugCle];
    if (nouveau) {
      return { status: 308, location: `/epreuves/${nouveau}${estMd ? ".md" : suite}${search}` };
    }
  }

  return null;
}

/** `/epreuves/<slug>.md` → renvoie `<slug>` si le chemin correspond, sinon `null`. */
export function slugMarkdownUrl(pathname: string): string | null {
  const m = /^\/epreuves\/([^/]+)\.md$/.exec(pathname);
  return m ? m[1]! : null;
}
