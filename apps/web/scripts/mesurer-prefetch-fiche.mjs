/**
 * Mesure le coût d'une vue de fiche : requêtes front (document, RSC, prefetch)
 * et requêtes API Django, puis le temps d'un clic sur « suivante ».
 *
 * Build de production Next.js + API Django déjà lancés. Chrome du système
 * (pas le Chromium téléchargé par Playwright).
 *
 * Préparation (une fois) :
 *   export DJANGO_DEBUG=true
 *   export DJANGO_SECRET_KEY=dev-insecure-key-change-in-prod
 *   export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
 *   export BELLECOPIE_FRONT_SECRET=mesure-locale-204
 *   # apps/web/.env.local : API_ORIGIN, BELLECOPIE_FRONT_SECRET, AUTH_SESSION_SECRET
 *   (cd apps/api && ../../.venv/bin/python manage.py migrate \
 *     && ../../.venv/bin/python manage.py seed_demo \
 *     && ../../.venv/bin/python manage.py ingest_annales)
 *   (cd apps/web && npm ci && npm run build)
 *
 * À chaque passe (cache de fetch Next froid) :
 *   rm -rf apps/web/.next/cache/fetch-cache
 *   # journal Django : stderr de runserver, ex. /tmp/mesure-204/api.log
 *   (cd apps/api && DJANGO_DEBUG=true DJANGO_SECRET_KEY=dev-insecure-key-change-in-prod \
 *     DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1 BELLECOPIE_FRONT_SECRET=mesure-locale-204 \
 *     ../../.venv/bin/python manage.py runserver 127.0.0.1:8000)
 *   (cd apps/web && npx next start -H 127.0.0.1 -p 3000)
 *   node scripts/mesurer-prefetch-fiche.mjs --journal /tmp/mesure-204/api.log --scenario direct
 *
 * Scénarios :
 *   vue              coût de la vue seule (aucun clic)
 *   direct           vue, puis clic sans survol (element.click)
 *   survol-immediat  vue, puis survol et clic dans la foulée
 *   survol           vue, survol, attente de la réponse prefetch, puis clic
 *
 * Le clic « hors formules » vise une épreuve sans copie Markdown (défaut :
 * x-ens_mp_maths-a_2018, voisine 2017). Le temps mesuré va du clic à l'année
 * affichée dans les pastilles.
 */

import { closeSync, fstatSync, openSync, readSync } from "node:fs";
import { mkdir, writeFile } from "node:fs/promises";
import { dirname } from "node:path";
import { chromium } from "playwright";

const SILENCE_MS = 800;
const PLAFOND_VUE_MS = 12_000;
const DELAI_JOURNAL_MS = 400;

function lireArguments(argv) {
  const opts = {
    base: "http://127.0.0.1:3000",
    slug: "x-ens_mp_maths-a_2018",
    journal: "",
    scenario: "direct",
    sortie: "",
    captures: "",
  };
  for (let i = 0; i < argv.length; i += 1) {
    const cle = argv[i];
    const valeur = argv[i + 1];
    if (cle === "--base") opts.base = valeur;
    else if (cle === "--slug") opts.slug = valeur;
    else if (cle === "--journal") opts.journal = valeur;
    else if (cle === "--scenario") opts.scenario = valeur;
    else if (cle === "--sortie") opts.sortie = valeur;
    else if (cle === "--captures") opts.captures = valeur;
    else if (cle === "--help") {
      console.log("node scripts/mesurer-prefetch-fiche.mjs [--scenario vue|direct|survol-immediat|survol]");
      process.exit(0);
    } else continue;
    i += 1;
  }
  const scenarios = new Set(["vue", "direct", "survol-immediat", "survol"]);
  if (!scenarios.has(opts.scenario)) {
    throw new Error(`Scénario inconnu : ${opts.scenario}`);
  }
  opts.base = opts.base.replace(/\/$/, "");
  return opts;
}

function offsetFichier(chemin) {
  if (!chemin) return 0;
  try {
    const fd = openSync(chemin, "r");
    const taille = fstatSync(fd).size;
    closeSync(fd);
    return taille;
  } catch {
    return 0;
  }
}

function lireDepuis(chemin, offset) {
  const fd = openSync(chemin, "r");
  try {
    const taille = fstatSync(fd).size;
    if (taille <= offset) return { texte: "", offset: taille };
    const buf = Buffer.alloc(taille - offset);
    readSync(fd, buf, 0, buf.length, offset);
    return { texte: buf.toString("utf8"), offset: taille };
  } finally {
    closeSync(fd);
  }
}

function cheminSansRsc(url) {
  const u = new URL(url);
  u.searchParams.delete("_rsc");
  const recherche = u.searchParams.toString();
  return `${u.pathname}${recherche ? `?${recherche}` : ""}`;
}

function estRequeteRsc(requete) {
  const entetes = requete.headers;
  return (
    entetes.rsc === "1" ||
    entetes["next-router-prefetch"] != null ||
    entetes["next-router-segment-prefetch"] != null ||
    requete.url.includes("_rsc=")
  );
}

function estPrefetch(requete) {
  const entetes = requete.headers;
  return (
    entetes["next-router-prefetch"] != null ||
    entetes["next-router-segment-prefetch"] != null ||
    entetes.purpose === "prefetch" ||
    entetes["sec-purpose"] === "prefetch"
  );
}

function classerCible(chemin, liens) {
  const brut = chemin.split("?")[0];
  if (liens.suivante && brut === new URL(liens.suivante, "http://local").pathname) return "suivante";
  if (liens.precedente && brut === new URL(liens.precedente, "http://local").pathname) {
    return "precedente";
  }
  if (liens.depot) {
    const depot = new URL(liens.depot, "http://local");
    if (brut === depot.pathname) return "depot";
  }
  if (liens.courante && brut === new URL(liens.courante, "http://local").pathname) return "memeFiche";
  return "autres";
}

function resumeFront(requetes, liens) {
  const prefetchParCible = {
    precedente: 0,
    suivante: 0,
    depot: 0,
    memeFiche: 0,
    autres: 0,
  };
  const rscParCible = { ...prefetchParCible };
  let document = 0;
  let statiques = 0;
  let autres = 0;
  const urlsPrefetch = [];
  for (const requete of requetes) {
    const url = new URL(requete.url);
    if (url.pathname.startsWith("/_next/static") || url.pathname.startsWith("/_next/image")) {
      statiques += 1;
      continue;
    }
    if (requete.resourceType === "document" && !estRequeteRsc(requete)) {
      document += 1;
      continue;
    }
    if (!estRequeteRsc(requete)) {
      autres += 1;
      continue;
    }
    const cible = classerCible(cheminSansRsc(requete.url), liens);
    rscParCible[cible] += 1;
    if (estPrefetch(requete)) {
      prefetchParCible[cible] += 1;
      urlsPrefetch.push(cheminSansRsc(requete.url));
    }
  }
  return {
    document,
    statiques,
    autres,
    rscParCible,
    prefetchParCible,
    urlsPrefetch,
  };
}

function slugDansCheminApi(chemin) {
  const detail = chemin.match(/^\/api\/catalog\/epreuves\/([^/]+)\/?$/);
  if (detail) return decodeURIComponent(detail[1]);
  const validations = chemin.match(/^\/api\/catalog\/epreuves\/([^/]+)\/validations\/?$/);
  if (validations) return decodeURIComponent(validations[1]);
  const fils = chemin.match(/^\/api\/catalog\/discussions\/epreuves\/([^/]+)\/?$/);
  if (fils) return decodeURIComponent(fils[1]);
  return null;
}

function resumeApi(texte, liens) {
  const slugs = {
    courante: liens.courante ? decodeURIComponent(new URL(liens.courante, "http://local").pathname.split("/").pop()) : "",
    precedente: liens.precedente
      ? decodeURIComponent(new URL(liens.precedente, "http://local").pathname.split("/").pop())
      : "",
    suivante: liens.suivante
      ? decodeURIComponent(new URL(liens.suivante, "http://local").pathname.split("/").pop())
      : "",
  };
  const compte = { courante: 0, precedente: 0, suivante: 0, liste: 0, autres: 0, total: 0 };
  const lignes = [];
  for (const ligne of texte.split("\n")) {
    const match = ligne.match(/"(GET|HEAD|POST) ([^ ]+) HTTP\//);
    if (!match || !match[2].startsWith("/api/")) continue;
    const chemin = match[2].split("?")[0];
    compte.total += 1;
    lignes.push(`${match[1]} ${match[2]}`);
    const slug = slugDansCheminApi(chemin);
    if (slug && slug === slugs.courante) compte.courante += 1;
    else if (slug && slug === slugs.precedente) compte.precedente += 1;
    else if (slug && slug === slugs.suivante) compte.suivante += 1;
    else if (chemin === "/api/catalog/epreuves" || chemin === "/api/catalog/epreuves/") compte.liste += 1;
    else compte.autres += 1;
  }
  return { ...compte, lignes };
}

async function attendreSilence(page, depuis) {
  let dernier = Date.now();
  const onRequest = () => {
    dernier = Date.now();
  };
  page.on("request", onRequest);
  const debut = Date.now();
  while (Date.now() - dernier < SILENCE_MS && Date.now() - debut < PLAFOND_VUE_MS) {
    await page.waitForTimeout(100);
  }
  page.off("request", onRequest);
  return { silenceMs: Date.now() - dernier, dureeMs: Date.now() - depuis };
}

async function liensDeLaPage(page, base) {
  return page.evaluate((origine) => {
    const abs = (href) => (href ? new URL(href, origine).pathname + new URL(href, origine).search : null);
    const precedente = document.querySelector('a[rel="prev"]')?.getAttribute("href") ?? null;
    const suivante = document.querySelector('a[rel="next"]')?.getAttribute("href") ?? null;
    const depot =
      [...document.querySelectorAll("a")].find((a) => a.textContent?.includes("Déposer ma copie"))?.getAttribute("href") ??
      null;
    return {
      courante: location.pathname,
      precedente: precedente ? abs(precedente) : null,
      suivante: suivante ? abs(suivante) : null,
      depot: depot ? abs(depot) : null,
      texteSuivante: document.querySelector('a[rel="next"]')?.textContent?.trim() ?? null,
    };
  }, base);
}

function anneeDuLibelle(texte) {
  const match = texte?.match(/(19|20)\d{2}/);
  return match ? Number(match[0]) : null;
}

async function mesurerClic(page, scenario) {
  if (scenario === "vue") return null;
  const lien = page.locator('a[rel="next"]');
  await lien.waitFor({ state: "visible" });
  const href = await lien.getAttribute("href");
  const texte = (await lien.textContent()) ?? "";
  const annee = anneeDuLibelle(texte);
  if (!href || annee == null) throw new Error("Lien « suivante » introuvable ou sans année.");

  let prefetchVu = false;
  const onResponse = (reponse) => {
    const requete = reponse.request();
    const entetes = requete.headers();
    const url = requete.url();
    if (!url.includes(new URL(href, page.url()).pathname)) return;
    if (
      entetes["next-router-prefetch"] != null ||
      entetes["next-router-segment-prefetch"] != null ||
      entetes.rsc === "1"
    ) {
      prefetchVu = true;
    }
  };
  page.on("response", onResponse);

  if (scenario === "survol" || scenario === "survol-immediat") {
    await lien.hover();
  }
  if (scenario === "survol") {
    const debutAttente = Date.now();
    while (!prefetchVu && Date.now() - debutAttente < 4000) {
      await page.waitForTimeout(50);
    }
    await page.waitForTimeout(100);
  }

  const t0 = performance.now();
  if (scenario === "direct") {
    await lien.evaluate((el) => el.click());
  } else if (scenario === "survol-immediat") {
    await lien.click({ noWaitAfter: true });
  } else {
    await lien.evaluate((el) => el.click());
  }
  await page.waitForFunction(
    (anneeAttendue) => (document.querySelector(".fiche__pastilles")?.textContent ?? "").includes(String(anneeAttendue)),
    annee,
    { timeout: 20_000 },
  );
  const ms = Math.round(performance.now() - t0);
  page.off("response", onResponse);
  return { scenario, annee, ms, prefetchPendantSurvol: prefetchVu, href };
}

async function capturer(browser, base, slug, dossier) {
  await mkdir(dossier, { recursive: true });
  const vues = [
    { nom: "bureau", viewport: { width: 1440, height: 900 } },
    { nom: "mobile", viewport: { width: 390, height: 844 } },
  ];
  for (const vue of vues) {
    const context = await browser.newContext({ viewport: vue.viewport, locale: "fr-FR" });
    const page = await context.newPage();
    await page.goto(`${base}/epreuves/${slug}`, { waitUntil: "networkidle" });
    await page.waitForSelector("h1");
    await page.screenshot({ path: `${dossier}/fiche-${vue.nom}.png` });
    await context.close();
  }
}

async function main() {
  const opts = lireArguments(process.argv.slice(2));
  const offset = offsetFichier(opts.journal);
  const requetes = [];
  const browser = await chromium.launch({ channel: "chrome", headless: true });
  try {
    if (opts.captures) await capturer(browser, opts.base, opts.slug, opts.captures);

    const context = await browser.newContext({
      viewport: { width: 1440, height: 900 },
      locale: "fr-FR",
    });
    const page = await context.newPage();
    page.on("request", (requete) => {
      requetes.push({
        url: requete.url(),
        resourceType: requete.resourceType(),
        headers: requete.headers(),
      });
    });
    const debut = Date.now();
    await page.goto(`${opts.base}/epreuves/${opts.slug}`, { waitUntil: "load" });
    await page.waitForSelector("h1");
    const silence = await attendreSilence(page, debut);
    const liens = await liensDeLaPage(page, opts.base);
    const front = resumeFront(requetes, liens);
    await page.waitForTimeout(DELAI_JOURNAL_MS);
    const api = opts.journal
      ? resumeApi(lireDepuis(opts.journal, offset).texte, liens)
      : null;
    const clic = await mesurerClic(page, opts.scenario);
    const rapport = {
      scenario: opts.scenario,
      slug: opts.slug,
      url: `${opts.base}/epreuves/${opts.slug}`,
      liens,
      vueMs: silence.dureeMs,
      front,
      api,
      clic,
    };
    const json = JSON.stringify(rapport, null, 2);
    if (opts.sortie) {
      await mkdir(dirname(opts.sortie), { recursive: true });
      await writeFile(opts.sortie, json);
    }
    console.log(json);
  } finally {
    await browser.close();
  }
}

main().catch((erreur) => {
  console.error(erreur);
  process.exit(1);
});
