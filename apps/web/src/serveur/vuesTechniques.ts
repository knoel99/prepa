/**
 * Routes techniques, relais streaming vers Django et service des fichiers statiques :
 * `/healthz`, `/robots.txt`, `/sitemap.xml` (streamé), `/llms.txt`, `/epreuves/compte`,
 * `/epreuves/<slug>.md`, `/mcp`, `/api/catalog/documents/*`, `/figures/corriges/*`,
 * `/_next/static/*` et `public/*`.
 */
import { createReadStream, statSync } from "node:fs";
import type { IncomingMessage, ServerResponse } from "node:http";
import path from "node:path";
import { createGzip } from "node:zlib";

import { ApiException, detailEpreuve, lireTexte } from "../lib/api.ts";
import { cleClient, ENTETE_CLIENT } from "../lib/client.ts";
import { CACHE_FIGURE, cheminApiFigure, figureValide } from "../lib/figures.ts";
import { cheminsCatalogue, lireFiltres, parametresEnObjet } from "../lib/filtres.ts";
import { lireInstantane } from "../lib/instantane.ts";
import { texteLlms } from "../lib/llms.ts";
import { SITE_URL } from "../lib/marque.ts";
import { markdownFiche } from "../lib/markdownFiche.ts";
import { CORS_MCP, MAX_CORPS, traiterChargeMcp } from "../lib/mcp/http.ts";
import type { SourceCatalogue } from "../lib/mcp/serveur.ts";
import { ENTETES_TRANSMIS, entetesInternes, origineApi } from "../lib/origine.ts";
import { LIENS_LEGAUX } from "../lib/pagesLegales.ts";
import { facettes, filtrer, type FicheInstantane } from "../lib/recherche.ts";
import { statutAReprendre } from "../lib/reprise.ts";
import { VARIANTES_NON_INDEXEES } from "../lib/robots.ts";
import { cheminsSitemap } from "../lib/seo.ts";
import { slugValide } from "../lib/slug.ts";
import { poserSecretFront } from "../lib/secretFront.ts";
import { ouvrirFluxHttp, requeteHttp } from "./httpClient.ts";

// ------------------------------------------------------------ Helpers

function lecteurEntetesNode(req: IncomingMessage): { get(nom: string): string | null } {
  return {
    get(nom: string): string | null {
      const v = req.headers[nom.toLowerCase()];
      if (typeof v === "string") return v;
      if (Array.isArray(v)) return v.join(", ");
      return null;
    },
  };
}

export function accepteGzip(req: IncomingMessage): boolean {
  const ae = req.headers["accept-encoding"];
  return typeof ae === "string" && /\bgzip\b/i.test(ae);
}

// ------------------------------------------------------------ /healthz

export function reponseHealthz(): { status: number; headers: Record<string, string>; body: string } {
  return {
    status: 200,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
    body: JSON.stringify({ status: "ok" }),
  };
}

// ------------------------------------------------------------ /robots.txt

export function texteRobots(): string {
  const interdits = ["/api/", "/admin", "/healthz", ...VARIANTES_NON_INDEXEES];
  return [
    "User-Agent: *",
    "Allow: /",
    ...interdits.map((p) => `Disallow: ${p}`),
    "",
    `Sitemap: ${SITE_URL}/sitemap.xml`,
    "",
  ].join("\n");
}

// ------------------------------------------------------------ /sitemap.xml (streamé)

const PAGES_FIXES_SITEMAP = [
  { url: SITE_URL, freq: "weekly", prio: "1" },
  { url: `${SITE_URL}/epreuves`, freq: "weekly", prio: "0.8" },
  { url: `${SITE_URL}/couverture-x-ens`, freq: "daily", prio: "0.6" },
  { url: `${SITE_URL}/methode`, freq: "monthly", prio: "0.5" },
  { url: `${SITE_URL}/contribuer`, freq: "monthly", prio: "0.5" },
  { url: `${SITE_URL}/soutenir`, freq: "monthly", prio: "0.5" },
  ...LIENS_LEGAUX.map((l) => ({
    url: new URL(l.href, SITE_URL).href,
    freq: "yearly",
    prio: "0.3",
  })),
];

function locXml(chemin: string): string {
  return new URL(chemin, SITE_URL).href.replace(/&/g, "&amp;");
}

function attendreDrain(flux: NodeJS.WritableStream, res: ServerResponse): Promise<void> {
  return new Promise((resoudre) => {
    const fini = () => {
      flux.off("drain", fini);
      flux.off("error", fini);
      res.off("close", fini);
      resoudre();
    };
    flux.once("drain", fini);
    flux.once("error", fini);
    res.once("close", fini);
  });
}

/**
 * Écrit `/sitemap.xml` en flux par lots de 256 URL avec contre-pression (`drain`),
 * pour ne jamais accumuler plusieurs mégaoctets de tampons XML dans le tas V8.
 */
export async function ecrireSitemapXml(
  req: IncomingMessage,
  res: ServerResponse,
  fiches: FicheInstantane[],
): Promise<void> {
  const gzip = accepteGzip(req);
  res.setHeader("Content-Type", "application/xml; charset=utf-8");
  res.setHeader("Cache-Control", "public, s-maxage=3600, stale-while-revalidate=86400");
  res.setHeader("Vary", "Accept-Encoding");
  if (gzip) res.setHeader("Content-Encoding", "gzip");
  res.writeHead(200);
  if (req.method === "HEAD") {
    res.end();
    return;
  }

  const sortie = gzip ? createGzip({ level: 4 }) : res;
  if (gzip) sortie.pipe(res);

  let tampon = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n`;
  let compte = 0;
  const vider = async (): Promise<boolean> => {
    if (!tampon) return !res.destroyed;
    if (res.destroyed) return false;
    const ok = sortie.write(tampon);
    tampon = "";
    compte = 0;
    if (!ok) await attendreDrain(sortie, res);
    return !res.destroyed;
  };
  const ajouter = async (url: string, freq: string, prio: string): Promise<boolean> => {
    tampon += `<url><loc>${url}</loc><changefreq>${freq}</changefreq><priority>${prio}</priority></url>\n`;
    compte += 1;
    if (compte >= 256) return vider();
    return !res.destroyed;
  };

  for (const p of PAGES_FIXES_SITEMAP) {
    if (!(await ajouter(p.url, p.freq, p.prio))) return;
  }
  for (const c of cheminsCatalogue(fiches)) {
    if (!(await ajouter(locXml(c), "weekly", "0.6"))) return;
  }
  for (const f of fiches) {
    for (const c of cheminsSitemap(f)) {
      if (!(await ajouter(locXml(c), "monthly", "0.7"))) return;
    }
  }
  tampon += "</urlset>\n";
  await vider();
  if (!res.destroyed) sortie.end();
}

// ------------------------------------------------------------ /llms.txt

export async function corpsLlmsTxt(): Promise<string> {
  return texteLlms(await lireInstantane());
}

// ------------------------------------------------------------ /epreuves/compte

export async function repondreCompteCatalogue(
  searchParams: URLSearchParams,
  res: ServerResponse,
  head: boolean,
): Promise<void> {
  const fiches = await lireInstantane();
  if (!fiches) {
    const corps = JSON.stringify({ detail: "Catalogue momentanément indisponible." });
    res.writeHead(503, { "Content-Type": "application/json", "Cache-Control": "no-store" });
    res.end(head ? undefined : corps);
    return;
  }
  const etat = lireFiltres(parametresEnObjet(searchParams));
  const corps = JSON.stringify({ nombre: filtrer(fiches, etat).length, facettes: facettes(fiches, etat) });
  res.writeHead(200, { "Content-Type": "application/json", "Cache-Control": "public, max-age=60" });
  res.end(head ? undefined : corps);
}

// ------------------------------------------------------------ /epreuves/<slug>.md

export async function repondreMarkdownFiche(
  req: IncomingMessage,
  res: ServerResponse,
  slug: string,
  searchParams: URLSearchParams,
): Promise<void> {
  const envoyerTexte = (corps: string, status: number) => {
    res.writeHead(status, { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" });
    res.end(req.method === "HEAD" ? undefined : corps);
  };
  if (!slugValide(slug)) {
    envoyerTexte("Épreuve introuvable.\n", 404);
    return;
  }
  try {
    const mode = searchParams.get("mode") ?? undefined;
    const corps = await markdownFiche({ detail: detailEpreuve, texte: lireTexte }, slug, mode);
    const canon = `${SITE_URL}/epreuves/${slug}`;
    res.writeHead(200, {
      "Content-Type": "text/markdown; charset=utf-8",
      "Cache-Control": "public, s-maxage=300, stale-while-revalidate=86400",
      Link: `<${canon}>; rel="canonical"`,
    });
    res.end(req.method === "HEAD" ? undefined : corps);
  } catch (error) {
    if (error instanceof ApiException && error.status === 404) {
      envoyerTexte("Épreuve introuvable.\n", 404);
      return;
    }
    envoyerTexte("Catalogue momentanément indisponible.\n", 503);
  }
}

// ------------------------------------------------------------ /mcp

const sourceMcp: SourceCatalogue = {
  fiches: lireInstantane,
  detail: detailEpreuve,
  texte: lireTexte,
};

function lireCorpsNodeBorne(req: IncomingMessage, maxOctets: number): Promise<Buffer | null> {
  return new Promise((resoudre, rejeter) => {
    const morceaux: Buffer[] = [];
    let total = 0;
    let trop = false;
    req.on("data", (m: Buffer) => {
      if (trop) return;
      total += m.length;
      if (total > maxOctets) {
        trop = true;
        req.resume();
        resoudre(null);
        return;
      }
      morceaux.push(m);
    });
    req.on("end", () => {
      if (trop) return;
      resoudre(morceaux.length === 1 ? morceaux[0]! : Buffer.concat(morceaux, total));
    });
    req.on("error", rejeter);
  });
}

export async function repondreMcp(req: IncomingMessage, res: ServerResponse): Promise<void> {
  const method = req.method ?? "GET";
  if (method === "OPTIONS") {
    res.writeHead(204, { ...CORS_MCP, "Cache-Control": "no-store" });
    res.end();
    return;
  }
  if (method !== "POST") {
    res.writeHead(405, {
      "Content-Type": "application/json",
      "Cache-Control": "no-store",
      Allow: "POST, OPTIONS",
      ...CORS_MCP,
    });
    res.end(
      JSON.stringify({
        jsonrpc: "2.0",
        error: { code: -32000, message: "Méthode non permise : ce serveur MCP est sans état, utilisez POST." },
        id: null,
      }),
    );
    return;
  }

  const declare = Number(req.headers["content-length"] ?? "0");
  if (Number.isFinite(declare) && declare > MAX_CORPS) {
    res.writeHead(413, { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP });
    res.end(JSON.stringify({ jsonrpc: "2.0", error: { code: -32000, message: "Requête trop volumineuse." }, id: null }));
    return;
  }

  const octets = await lireCorpsNodeBorne(req, MAX_CORPS);
  if (!octets) {
    res.writeHead(413, { "Content-Type": "application/json", "Cache-Control": "no-store", ...CORS_MCP });
    res.end(JSON.stringify({ jsonrpc: "2.0", error: { code: -32000, message: "Requête trop volumineuse." }, id: null }));
    return;
  }

  const sortie = await traiterChargeMcp(octets.toString("utf8"), lecteurEntetesNode(req), sourceMcp);
  res.writeHead(sortie.statut, sortie.entetes);
  res.end(sortie.corps ?? undefined);
}

// ------------------------------------------------------------ Relais /api/catalog/documents/*

const NON_RELAYES = new Set([
  "connection",
  "keep-alive",
  "transfer-encoding",
  "x-bellecopie-front",
]);

/** Prépare les en-têtes sortants d'un relais document (utilisé aussi par les tests). */
export function preparerEntetesRelais(entetesEntrants: Headers): Record<string, string> {
  const entetes = entetesInternes(entetesEntrants);
  entetes.set(ENTETE_CLIENT, cleClient(entetesEntrants));
  for (const nom of ["host", "connection", "content-length"]) entetes.delete(nom);
  const out: Record<string, string> = {};
  entetes.forEach((v, k) => {
    out[k] = v;
  });
  return out;
}

const NON_RELAYES_ENTRANT = new Set<string>([
  "host",
  "connection",
  "keep-alive",
  "transfer-encoding",
  "content-length",
  "x-bellecopie-front",
  ENTETE_CLIENT,
  ...ENTETES_TRANSMIS,
]);

/** Prépare les en-têtes sortants côté Node sans instancier Web `Headers` (évite `undici`). */
export function preparerEntetesRelaisNode(req: Pick<IncomingMessage, "headers">): Record<string, string> {
  const out: Record<string, string> = {};
  for (const [k, v] of Object.entries(req.headers)) {
    const cle = k.toLowerCase();
    if (NON_RELAYES_ENTRANT.has(cle)) continue;
    if (typeof v === "string") out[cle] = v;
    else if (Array.isArray(v)) out[cle] = v.join(", ");
  }
  poserSecretFront(out);
  out[ENTETE_CLIENT] = cleClient(lecteurEntetesNode(req as IncomingMessage));
  return out;
}

/** Relais Web Request→Response (conservé pour compatibilité directe des tests unitaires). */
export async function relayerDocumentWeb(request: Request): Promise<Response> {
  const { pathname, search } = new URL(request.url);
  const headers = preparerEntetesRelais(request.headers);
  let amont: Response;
  try {
    amont = await fetch(`${origineApi()}${pathname}${search}`, {
      method: request.method,
      headers,
      redirect: "manual",
      cache: "no-store",
      signal: AbortSignal.timeout(60_000),
    });
  } catch {
    return new Response("service momentanément indisponible", {
      status: 503,
      headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" },
    });
  }
  const sortie = new Headers(amont.headers);
  for (const nom of ["connection", "keep-alive", "transfer-encoding", "content-encoding", "content-length", "x-bellecopie-front"]) {
    sortie.delete(nom);
  }
  return new Response(request.method === "HEAD" ? null : amont.body, { status: amont.status, headers: sortie });
}

/** Relais streaming `node:http` vers Django (zéro buffering et zéro `undici`). */
export async function relayerDocumentNode(
  req: IncomingMessage,
  res: ServerResponse,
  pathnameBrut: string,
  search: string,
): Promise<void> {
  const headers = preparerEntetesRelaisNode(req);
  const method = req.method === "HEAD" ? "HEAD" : "GET";
  try {
    const amont = await ouvrirFluxHttp(`${origineApi()}${pathnameBrut}${search}`, {
      method,
      headers,
      delaiMs: 60_000,
      decompresser: false,
    });
    for (const [k, v] of Object.entries(amont.headers)) {
      const cle = k.toLowerCase();
      if (v === undefined || NON_RELAYES.has(cle)) continue;
      res.setHeader(cle, v);
    }
    res.writeHead(amont.status);
    if (method === "HEAD") {
      amont.detruire();
      res.end();
      return;
    }
    res.on("close", () => amont.detruire());
    amont.flux.on("error", () => {
      if (!res.writableEnded) res.end();
    });
    amont.flux.pipe(res);
  } catch {
    res.writeHead(503, { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" });
    res.end(method === "HEAD" ? undefined : "service momentanément indisponible");
  }
}

// ------------------------------------------------------------ Relais /figures/corriges/<slug>/<fichier>

const MAX_OCTETS_FIGURE = 2 * 1024 * 1024;
const DELAIS_FIGURE_MS = [150, 400];

export async function relayerFigureSvg(
  req: IncomingMessage,
  res: ServerResponse,
  slug: string,
  fichier: string,
): Promise<void> {
  const head = req.method === "HEAD";
  const sansCache = (msg: string, status: number) => {
    res.writeHead(status, { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" });
    res.end(head ? undefined : msg);
  };
  const nom = figureValide(slug, fichier);
  if (!nom) {
    sansCache("figure introuvable", 404);
    return;
  }

  const headers: Record<string, string> = {
    Accept: "image/svg+xml",
    [ENTETE_CLIENT]: cleClient(lecteurEntetesNode(req)),
  };
  poserSecretFront(headers);

  const url = `${origineApi()}${cheminApiFigure(slug, nom)}`;
  let amont;
  for (let essai = 0; essai < 3; essai += 1) {
    const h = essai === 0 ? headers : { ...headers, "x-bellecopie-tentative": String(essai + 1) };
    try {
      amont = await requeteHttp(url, { headers: h, delaiMs: 20_000, maxOctets: MAX_OCTETS_FIGURE });
      if (!statutAReprendre(amont.status) || essai === 2) break;
    } catch (err) {
      if (err instanceof Error && err.message === "Réponse trop volumineuse") {
        sansCache("figure trop lourde", 502);
        return;
      }
      if (essai === 2) {
        sansCache("service momentanément indisponible", 503);
        return;
      }
    }
    await new Promise((r) => setTimeout(r, DELAIS_FIGURE_MS[Math.min(essai, DELAIS_FIGURE_MS.length - 1)]!));
  }

  if (!amont) {
    sansCache("service momentanément indisponible", 503);
    return;
  }
  if (amont.status === 404) {
    sansCache("figure introuvable", 404);
    return;
  }
  const ct = String(amont.headers["content-type"] ?? "");
  if (amont.status < 200 || amont.status >= 300 || !ct.startsWith("image/svg+xml")) {
    sansCache("figure indisponible", 502);
    return;
  }

  res.writeHead(200, {
    "Content-Type": "image/svg+xml",
    "Cache-Control": CACHE_FIGURE,
    "X-Robots-Tag": "noindex",
    "Content-Length": String(amont.corps.length),
  });
  res.end(head ? undefined : amont.corps);
}

// ------------------------------------------------------------ Fichiers statiques

const TYPES_MIME: Record<string, string> = {
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".webp": "image/webp",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".woff": "font/woff",
  ".ttf": "font/ttf",
  ".txt": "text/plain; charset=utf-8",
};

const COMPRESSIBLES = new Set([".css", ".js", ".mjs", ".svg", ".json", ".txt"]);

/** Sert un fichier statique sous `racine` en streaming, avec `ETag` et contrôle de traversée. */
export function servirFichierStatique(
  req: IncomingMessage,
  res: ServerResponse,
  racine: string,
  cheminRelatif: string,
  cacheControl: string,
): boolean {
  let decode: string;
  try {
    decode = decodeURIComponent(cheminRelatif);
  } catch {
    return false;
  }
  if (decode.includes("\0")) return false;
  const absolu = path.resolve(racine, decode.replace(/^\/+/, ""));
  const base = path.resolve(racine);
  if (absolu !== base && !absolu.startsWith(`${base}${path.sep}`)) return false;

  let st;
  try {
    st = statSync(absolu);
  } catch {
    return false;
  }
  if (!st.isFile()) return false;

  const ext = path.extname(absolu).toLowerCase();
  const mime = TYPES_MIME[ext] ?? "application/octet-stream";
  const etag = `W/"${st.size.toString(16)}-${Math.trunc(st.mtimeMs).toString(16)}"`;

  res.setHeader("Content-Type", mime);
  res.setHeader("Cache-Control", cacheControl);
  res.setHeader("ETag", etag);

  if (req.headers["if-none-match"] === etag) {
    res.writeHead(304);
    res.end();
    return true;
  }

  const compresser = COMPRESSIBLES.has(ext) && st.size >= 1024 && accepteGzip(req);
  if (compresser) {
    res.setHeader("Content-Encoding", "gzip");
    res.setHeader("Vary", "Accept-Encoding");
  } else {
    res.setHeader("Content-Length", String(st.size));
  }

  res.writeHead(200);
  if (req.method === "HEAD") {
    res.end();
    return true;
  }
  const flux = createReadStream(absolu);
  flux.on("error", () => {
    if (!res.writableEnded) res.end();
  });
  if (compresser) {
    flux.pipe(createGzip({ level: 4 })).pipe(res);
  } else {
    flux.pipe(res);
  }
  return true;
}
