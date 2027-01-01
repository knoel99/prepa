/**
 * Serveur HTTP SSR léger Node 22 pour Sujets et corrigés.ai.
 *
 * Remplace `next-server` + React RSC + `next-swc` + `@vercel/og` par un unique
 * processus Node (`node:http`) sans dépendance runtime lourde :
 * - keepAliveTimeout = 65 s (cohérent avec le proxy Render, évite les 502) ;
 * - en-têtes de sécurité et CSP sans script sur figures SVG et logos ;
 * - compression gzip à la volée sur les pages HTML et réponses textuelles ≥ 1 Ko ;
 * - assets statiques sous `/_next/static/*` (compatibilité mesure d'audience) et `public/*`.
 */
import { readFileSync } from "node:fs";
import http, { type IncomingMessage, type ServerResponse } from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { getHeapStatistics } from "node:v8";
import { gzipSync } from "node:zlib";

import { FAMILLES } from "../lib/banques.ts";
import { lienDon } from "../lib/don.ts";
import { parametresEnObjet } from "../lib/filtres.ts";
import { lireInstantane } from "../lib/instantane.ts";
import { colonnesPied, effectifsFamilles, type FicheInstantane } from "../lib/recherche.ts";
import { rendreDocument } from "./html.ts";
import { entetesSecuritePour, evaluerRedirection, slugMarkdownUrl, verifierAccesApi } from "./routage.ts";
import { vueAccueil, vueCatalogue, vueErreurServeur, vueFicheEpreuve, vueIntrouvable, type ResultatPage } from "./vuesCatalogue.ts";
import {
  vueConfidentialite,
  vueContribuer,
  vueCouvertureXEns,
  vueCouvertureXEnsEpreuves,
  vueMentionsLegales,
  vueMethode,
  vueSoutenir,
  vueStatistiques,
} from "./vuesContenu.ts";
import {
  accepteGzip,
  corpsLlmsTxt,
  ecrireSitemapXml,
  relayerDocumentNode,
  relayerFigureSvg,
  repondreCompteCatalogue,
  repondreMarkdownFiche,
  repondreMcp,
  reponseHealthz,
  servirFichierStatique,
  texteRobots,
} from "./vuesTechniques.ts";

function trouverRacineWeb(): string {
  const ici = path.dirname(fileURLToPath(import.meta.url));
  // Bundle (`dist/server.mjs`) : parent = apps/web ; source (`src/serveur/index.ts`) : 2 niveaux au-dessus.
  if (path.basename(ici) === "dist") return path.dirname(ici);
  return path.resolve(ici, "../..");
}

function lireVersionAssets(dossierDist: string): string {
  try {
    const manifest = JSON.parse(readFileSync(path.join(dossierDist, "manifest.json"), "utf8")) as { version?: string };
    return typeof manifest.version === "string" ? manifest.version : "";
  } catch {
    return "";
  }
}

function envoyerTexteCompresse(
  req: IncomingMessage,
  res: ServerResponse,
  status: number,
  contentType: string,
  cacheControl: string,
  corps: string,
): void {
  const brut = Buffer.from(corps, "utf8");
  const compresser = brut.length >= 1024 && accepteGzip(req);
  const donnees = compresser ? gzipSync(brut, { level: 4 }) : brut;
  const headers: Record<string, string> = {
    "Content-Type": contentType,
    "Cache-Control": cacheControl,
    "Content-Length": String(donnees.length),
  };
  if (compresser) {
    headers["Content-Encoding"] = "gzip";
    headers.Vary = "Accept-Encoding";
  }
  res.writeHead(status, headers);
  res.end(req.method === "HEAD" ? undefined : donnees);
}

const ROBOTS_TXT = texteRobots();

async function envoyerPage(
  req: IncomingMessage,
  res: ServerResponse,
  resultat: ResultatPage,
  chemin: string,
  fiches: FicheInstantane[] | null,
  versionAssets: string,
): Promise<void> {
  if (resultat.type === "redirect") {
    res.writeHead(resultat.status, { Location: resultat.location });
    res.end();
    return;
  }
  const soutenir = lienDon() !== null;
  const familles = (fiches ? effectifsFamilles(fiches) : FAMILLES).map(({ id, libelle }) => ({ id, libelle }));
  const colonnes = fiches ? colonnesPied(fiches) : [];
  const html = rendreDocument({
    meta: resultat.meta,
    corps: resultat.corps,
    chemin,
    q: resultat.q,
    familles,
    colonnes,
    soutenir,
    versionAssets,
    avecKatexCss: resultat.avecKatexCss,
  });
  envoyerTexteCompresse(req, res, resultat.status, "text/html; charset=utf-8", resultat.cacheControl, html);
}

export function creerServeurHttp(racineWeb = trouverRacineWeb()): http.Server {
  const dossierDist = path.join(racineWeb, "dist");
  const dossierStatic = path.join(dossierDist, "static");
  const dossierPublic = path.join(racineWeb, "public");
  const versionAssets = lireVersionAssets(dossierDist);

  const traiter = async (req: IncomingMessage, res: ServerResponse): Promise<void> => {
    const brutUrl = req.url ?? "/";
    const idxQ = brutUrl.indexOf("?");
    const pathnameBrut = idxQ === -1 ? brutUrl : brutUrl.slice(0, idxQ);
    const search = idxQ === -1 ? "" : brutUrl.slice(idxQ);
    const method = req.method ?? "GET";

    // En-têtes de sécurité (CSP sans script sur figures et logos).
    for (const { key, value } of entetesSecuritePour(pathnameBrut)) {
      res.setHeader(key, value);
    }

    // 1. Contrôle strict `/api/*` sur le chemin brut (avant décodage).
    const decisionApi = verifierAccesApi(pathnameBrut, method);
    if (decisionApi) {
      if (decisionApi.action === "refuser") {
        const h: Record<string, string> = { "Content-Type": "application/json", "Cache-Control": "no-store" };
        if (decisionApi.allow) h.Allow = decisionApi.allow;
        res.writeHead(decisionApi.status, h);
        res.end(method === "HEAD" ? undefined : JSON.stringify(decisionApi.body));
        return;
      }
      await relayerDocumentNode(req, res, pathnameBrut, search);
      return;
    }

    // 2. Redirections permanentes (301 domaines, 308 slash final, ancien accueil, retraits, slugs).
    const host = (typeof req.headers["x-forwarded-host"] === "string" ? req.headers["x-forwarded-host"] : req.headers.host);
    const redir = evaluerRedirection(host, pathnameBrut, search);
    if (redir) {
      res.writeHead(redir.status, { Location: redir.location });
      res.end();
      return;
    }

    // 3. `/mcp` accepte POST / OPTIONS (et renvoie 405 pour le reste).
    if (pathnameBrut === "/mcp") {
      await repondreMcp(req, res);
      return;
    }

    // Toutes les autres routes sont en lecture seule.
    if (method !== "GET" && method !== "HEAD") {
      res.writeHead(405, { Allow: "GET, HEAD", "Content-Type": "text/plain; charset=utf-8" });
      res.end("Méthode non permise");
      return;
    }

    // 4. Sonde Render `/healthz` (aucun appel API).
    if (pathnameBrut === "/healthz") {
      const hz = reponseHealthz();
      res.writeHead(hz.status, hz.headers);
      res.end(method === "HEAD" ? undefined : hz.body);
      return;
    }

    // 5. Assets de build (`/_next/static/*` : conserve le préfixe attendu par `scripts/audience.py`).
    if (pathnameBrut.startsWith("/_next/static/")) {
      const rel = pathnameBrut.slice("/_next/static/".length);
      const cache = search.includes("v=") ? "public, max-age=31536000, immutable" : "public, max-age=3600";
      if (servirFichierStatique(req, res, dossierStatic, rel, cache)) return;
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end(method === "HEAD" ? undefined : "Not Found");
      return;
    }

    // 6. Figures SVG des corrigés (`/figures/corriges/<slug>/<fichier>.svg`).
    if (pathnameBrut.startsWith("/figures/corriges/")) {
      const segs = pathnameBrut.slice("/figures/corriges/".length).split("/");
      if (segs.length === 2) {
        let slug: string;
        let fichier: string;
        try {
          slug = decodeURIComponent(segs[0]!);
          fichier = decodeURIComponent(segs[1]!);
        } catch {
          res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" });
          res.end(method === "HEAD" ? undefined : "figure introuvable");
          return;
        }
        await relayerFigureSvg(req, res, slug, fichier);
        return;
      }
    }

    // 7. Fichiers techniques SEO / IA.
    if (pathnameBrut === "/robots.txt") {
      envoyerTexteCompresse(req, res, 200, "text/plain; charset=utf-8", "public, s-maxage=3600", ROBOTS_TXT);
      return;
    }
    if (pathnameBrut === "/sitemap.xml") {
      const fiches = (await lireInstantane()) ?? [];
      await ecrireSitemapXml(req, res, fiches);
      return;
    }
    if (pathnameBrut === "/llms.txt") {
      const corps = await corpsLlmsTxt();
      envoyerTexteCompresse(req, res, 200, "text/plain; charset=utf-8", "public, s-maxage=300, stale-while-revalidate=3600", corps);
      return;
    }

    // 8. Fichiers statiques de `public/` (`/favicon.ico`, `/og-image.png`, `/logos/*`).
    if (pathnameBrut !== "/" && (pathnameBrut.includes(".") || pathnameBrut.startsWith("/logos/"))) {
      const mdSlug = slugMarkdownUrl(pathnameBrut);
      if (!mdSlug && servirFichierStatique(req, res, dossierPublic, pathnameBrut, "public, max-age=86400")) {
        return;
      }
    }

    const searchParams = new URLSearchParams(search.startsWith("?") ? search.slice(1) : "");

    // 9. Routes JSON et Markdown du catalogue.
    if (pathnameBrut === "/epreuves/compte") {
      await repondreCompteCatalogue(searchParams, res, method === "HEAD");
      return;
    }
    const slugMd = slugMarkdownUrl(pathnameBrut);
    if (slugMd) {
      let decode = slugMd;
      try {
        decode = decodeURIComponent(slugMd);
      } catch {
        // slugValide rejettera
      }
      await repondreMarkdownFiche(req, res, decode, searchParams);
      return;
    }
    const mMdRoute = /^\/epreuves\/([^/]+)\/markdown$/.exec(pathnameBrut);
    if (mMdRoute) {
      let decode = mMdRoute[1]!;
      try {
        decode = decodeURIComponent(decode);
      } catch {
        // slugValide rejettera
      }
      await repondreMarkdownFiche(req, res, decode, searchParams);
      return;
    }

    // 10. Pages HTML SSR.
    const spObj = parametresEnObjet(searchParams);

    if (pathnameBrut === "/") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueAccueil(fiches), "/", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/epreuves") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueCatalogue(spObj, fiches), "/epreuves", fiches, versionAssets);
      return;
    }
    const mFiche = /^\/epreuves\/([^/]+)$/.exec(pathnameBrut);
    if (mFiche) {
      let slug: string;
      try {
        slug = decodeURIComponent(mFiche[1]!);
      } catch {
        const fiches = await lireInstantane();
        await envoyerPage(req, res, vueIntrouvable(), pathnameBrut, fiches, versionAssets);
        return;
      }
      const fiches = await lireInstantane();
      const resultat = await vueFicheEpreuve(slug, spObj, fiches);
      await envoyerPage(req, res, resultat, pathnameBrut, fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/methode") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueMethode(fiches, dossierDist), "/methode", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/contribuer") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueContribuer(), "/contribuer", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/soutenir") {
      const [fiches, resultat] = await Promise.all([lireInstantane(), vueSoutenir()]);
      await envoyerPage(req, res, resultat, "/soutenir", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/statistiques") {
      const [fiches, resultat] = await Promise.all([lireInstantane(), vueStatistiques(spObj)]);
      await envoyerPage(req, res, resultat, "/statistiques", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/couverture-x-ens") {
      const [fiches, resultat] = await Promise.all([lireInstantane(), vueCouvertureXEns()]);
      await envoyerPage(req, res, resultat, "/couverture-x-ens", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/couverture-x-ens/epreuves") {
      const [fiches, resultat] = await Promise.all([lireInstantane(), vueCouvertureXEnsEpreuves(spObj)]);
      await envoyerPage(req, res, resultat, "/couverture-x-ens/epreuves", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/mentions-legales") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueMentionsLegales(), "/mentions-legales", fiches, versionAssets);
      return;
    }
    if (pathnameBrut === "/confidentialite") {
      const fiches = await lireInstantane();
      await envoyerPage(req, res, vueConfidentialite(), "/confidentialite", fiches, versionAssets);
      return;
    }

    const fiches = await lireInstantane();
    await envoyerPage(req, res, vueIntrouvable(), pathnameBrut, fiches, versionAssets);
  };

  const serveur = http.createServer((req, res) => {
    traiter(req, res).catch((err) => {
      console.error("[serveur] erreur interne :", err instanceof Error ? err.message : err);
      if (res.headersSent) {
        if (!res.writableEnded) res.end();
        return;
      }
      const fiches = null;
      envoyerPage(req, res, vueErreurServeur(), req.url ?? "/", fiches, versionAssets).catch(() => {
        if (!res.writableEnded) {
          res.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
          res.end("Erreur interne");
        }
      });
    });
  });

  // Cohérent avec le proxy Render (idle timeout 60 s) : évite les 502 sur sockets réutilisées.
  const keepAlive = Number(process.env.KEEP_ALIVE_TIMEOUT) || 65_000;
  serveur.keepAliveTimeout = keepAlive;
  serveur.headersTimeout = keepAlive + 1_000;
  return serveur;
}

function lireArgsCli(argv: string[]): { host: string; port: number } {
  let host = process.env.HOST || process.env.HOSTNAME || "0.0.0.0";
  let port = Number(process.env.PORT) || 3000;
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i]!;
    if ((a === "-p" || a === "--port") && argv[i + 1]) {
      port = Number(argv[i + 1]);
      i += 1;
    } else if ((a === "-H" || a === "--hostname") && argv[i + 1]) {
      host = argv[i + 1]!;
      i += 1;
    }
  }
  return { host, port };
}

// Exécution directe (bundle `dist/server.mjs` ou `node src/serveur/index.ts`).
const estPointEntree =
  process.argv[1] &&
  path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));

if (estPointEntree) {
  const { host, port } = lireArgsCli(process.argv.slice(2));
  const serveur = creerServeurHttp();
  serveur.listen(port, host, () => {
    const aff = host === "0.0.0.0" ? "localhost" : host;
    const limiteMo = Math.round(getHeapStatistics().heap_size_limit / 1_048_576);
    console.log(`▲ Sujets et corrigés.ai prêt — Local: http://${aff}:${port} (tas V8 ≤ ${limiteMo} Mio)`);
  });
  const arreter = () => {
    serveur.close(() => process.exit(0));
    setTimeout(() => process.exit(0), 5_000).unref();
  };
  process.on("SIGTERM", arreter);
  process.on("SIGINT", arreter);
}
