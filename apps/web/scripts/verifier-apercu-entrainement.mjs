/**
 * Preuve #225 : /entrainement anonyme, sans cookie.
 * Chrome headless atteint networkidle. L'aperçu et « Créer mon compte »
 * sont dans le premier écran à 1280×800. Aucune requête de génération.
 *
 * Préalable : `npm run build` puis
 *   AUTH_SESSION_SECRET=dev-session-apercu API_ORIGIN=http://127.0.0.1:8000 \
 *     npx next start -H 127.0.0.1 -p 3000
 *
 *   node scripts/verifier-apercu-entrainement.mjs --captures /tmp/apercu-entrainement
 */

import { mkdir, writeFile } from "node:fs/promises";
import { chromium } from "playwright";

const VUES = [
  { nom: "1280", width: 1280, height: 800 },
  { nom: "390", width: 390, height: 844 },
];

function lireArguments(argv) {
  const opts = { base: "http://127.0.0.1:3000", captures: "" };
  for (let i = 0; i < argv.length; i += 1) {
    const cle = argv[i];
    const valeur = argv[i + 1];
    if (cle === "--base") opts.base = valeur;
    else if (cle === "--captures") opts.captures = valeur;
    else if (cle === "--help") {
      console.log("node scripts/verifier-apercu-entrainement.mjs [--base URL] [--captures DOSSIER]");
      process.exit(0);
    } else continue;
    i += 1;
  }
  opts.base = opts.base.replace(/\/$/, "");
  return opts;
}

function requeteInterdite(url, methode) {
  if (methode !== "GET" && methode !== "HEAD") return true;
  return /entrainement\/sujets|openrouter|anthropic|generativelanguage|api\.openai\.com/i.test(url);
}

const opts = lireArguments(process.argv.slice(2));
if (opts.captures) await mkdir(opts.captures, { recursive: true });

const browser = await chromium.launch({ channel: "chrome", headless: true });
const rapport = [];
let echec = false;

try {
  for (const vue of VUES) {
    const context = await browser.newContext({
      viewport: { width: vue.width, height: vue.height },
      locale: "fr-FR",
    });
    const page = await context.newPage();
    const requetes = [];
    page.on("request", (requete) => {
      requetes.push({ methode: requete.method(), url: requete.url() });
    });
    const reponse = await page.goto(`${opts.base}/entrainement`, {
      waitUntil: "networkidle",
      timeout: 20_000,
    });
    const statut = reponse?.status() ?? 0;
    const bouton = page.getByRole("link", { name: "Créer mon compte" });
    const boiteBouton = await bouton.boundingBox();
    const apercu = page.locator(".apercu-sujet__feuille");
    const boiteApercu = await apercu.boundingBox();
    const dejaCompte = page.getByRole("link", { name: "J'ai déjà un compte" });
    const hrefInscription = await bouton.getAttribute("href");
    const hrefConnexion = await dejaCompte.getAttribute("href");
    const mur = await page.getByText("La génération est liée au compte").count();
    const question = await page.getByText("Question 1").count();
    const debordement = await page.locator(".coque__contenu").evaluate((element) => ({
      scrollHeight: element.scrollHeight,
      clientHeight: element.clientHeight,
    }));
    const largeur = await page.evaluate(() => ({
      scrollWidth: document.documentElement.scrollWidth,
      clientWidth: document.documentElement.clientWidth,
    }));
    const boutonVisible =
      boiteBouton !== null &&
      boiteBouton.y >= 0 &&
      boiteBouton.y + boiteBouton.height <= vue.height;
    const apercuVisible =
      boiteApercu !== null && boiteApercu.y < vue.height && boiteApercu.y + 40 <= vue.height;
    const interdites = requetes.filter((requete) => requeteInterdite(requete.url, requete.methode));
    const prefetchEnsuite = requetes.filter((requete) =>
      /compte\/(?:connexion|inscription)\?ensuite=/.test(requete.url),
    );
    const ligne = {
      vue: `${vue.width}x${vue.height}`,
      statut,
      networkidle: true,
      hrefInscription,
      hrefConnexion,
      question,
      mur,
      boutonVisible,
      apercuVisible,
      bouton: boiteBouton,
      debordement,
      largeur,
      interdites: interdites.map((requete) => `${requete.methode} ${requete.url}`),
      prefetchEnsuite: prefetchEnsuite.map((requete) => requete.url),
    };
    const ko =
      statut !== 200 ||
      !boutonVisible ||
      !apercuVisible ||
      question < 1 ||
      mur !== 0 ||
      hrefInscription !== "/compte/inscription?ensuite=/entrainement" ||
      hrefConnexion !== "/compte/connexion?ensuite=/entrainement" ||
      interdites.length > 0 ||
      prefetchEnsuite.length > 0 ||
      debordement.scrollHeight > debordement.clientHeight + 1 ||
      largeur.scrollWidth > largeur.clientWidth + 1;
    if (ko) echec = true;
    rapport.push({ ...ligne, ok: !ko });
    if (opts.captures) {
      await page.screenshot({
        path: `${opts.captures}/entrainement-${vue.nom}.png`,
        fullPage: false,
      });
    }
    await context.close();
  }
} finally {
  await browser.close();
}

const texte = JSON.stringify(rapport, null, 2);
console.log(texte);
if (opts.captures) await writeFile(`${opts.captures}/rapport.json`, `${texte}\n`);
if (echec) process.exit(1);
