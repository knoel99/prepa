#!/usr/bin/env node
// Parcours utilisateur du site sur l'instance de lancer.sh, avec Playwright.
// Usage : node .claude/skills/verify-site/scripts/parcours.mjs [fonctionnalité…]
//   fonctionnalités : catalogue fiche figures redirections telephone (défaut : toutes)
// Preuves : data/generated/verification/<horodatage>/ (captures + rapport.json).
import { execSync } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const racine = execSync("git rev-parse --show-toplevel").toString().trim();
const etat = join(racine, "data/generated/verification/.instance");
const env = Object.fromEntries(
  readFileSync(join(etat, "env"), "utf8")
    .split("\n")
    .filter((l) => l.startsWith("export "))
    .map((l) => l.slice(7).split(/=(.*)/s).slice(0, 2)),
);
const WEB = env.VERIFY_WEB;
const SLUG = "demo_mp_maths-a_2024";
const FIGURE = `/figures/corriges/${SLUG}/q3-projection-orthogonale.svg`;

const { chromium } = createRequire(join(racine, "apps/web/package.json"))("playwright");
const horodatage = new Date().toISOString().replace(/[:.]/g, "-");
const preuves = join(racine, "data/generated/verification", horodatage);
mkdirSync(preuves, { recursive: true });

const rapport = [];
function verifier(fonction, constat, ok, detail = "") {
  rapport.push({ fonction, constat, ok, detail });
  console.log(`${ok ? "ok" : "KO"} [${fonction}] ${constat}${detail ? ` — ${detail}` : ""}`);
}

const parcours = {
  // Recherche GET sans JavaScript : le formulaire du bandeau mène au catalogue filtré.
  async catalogue(navigateur) {
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const page = await ctx.newPage();
    await page.goto(`${WEB}/`);
    const champ = page.getByRole("search", { name: "Rechercher une épreuve" }).locator('input[name="q"]').first();
    await champ.fill("maths");
    await Promise.all([page.waitForURL(/\/epreuves\?q=maths/), champ.press("Enter")]);
    verifier("catalogue", "recherche sans JS → /epreuves?q=maths", page.url().includes("/epreuves?q=maths"), page.url());
    const fiches = await page.locator('a[href^="/epreuves/"]').count();
    // Sans JS, le bouton d'une famille ne peut rien ouvrir : les lignes repliées sont
    // dans le HTML et une règle <noscript> les affiche (features/catalogue.md).
    verifier("catalogue", "sans JS, les fiches trouvées sont atteignables", fiches > 0, `${fiches} liens`);
    await page.screenshot({ path: join(preuves, "catalogue-sans-js.png"), fullPage: true });
    await ctx.close();

    const avecJs = await navigateur.newPage();
    await avecJs.goto(`${WEB}/epreuves?q=maths`, { waitUntil: "networkidle" });
    // Les lignes repliées sont dans le DOM : seules les lignes visibles comptent.
    const repliees = avecJs.locator("tr.catalogue__ligne--repliee");
    const masquees = (await repliees.count()) > 0 && !(await repliees.first().isVisible());
    verifier("catalogue", "avec JS, une famille repliée masque ses lignes", masquees, `${await repliees.count()} lignes repliées`);
    const famille = avecJs.locator('button.catalogue__groupe-bouton[aria-expanded="false"]').first();
    await famille.click();
    await avecJs.locator('button.catalogue__groupe-bouton[aria-expanded="true"]').first().waitFor();
    const ouvertes = await avecJs
      .locator('tr.catalogue__ligne:visible a[href^="/epreuves/"]:not([href*="?"])')
      .count();
    verifier("catalogue", "avec JS, familles dépliées → fiches listées", ouvertes > 0, `${ouvertes} liens`);
    await avecJs.screenshot({ path: join(preuves, "catalogue-avec-js.png"), fullPage: true });
    await avecJs.close();
  },

  // Onglets de la fiche : Corrigé IA avec bascule Brut | Guidé, puis Prompt.
  async fiche(navigateur) {
    const page = await navigateur.newPage();
    await page.goto(`${WEB}/epreuves/${SLUG}`);
    const onglets = await page.getByRole("tab").allInnerTexts();
    // L'onglet Prompt suit la présence du sujet (la démo n'en a pas : features/fiche.md).
    const api = await fetch(`${env.VERIFY_API}/api/catalog/epreuves/${SLUG}/`, {
      headers: { "X-Bellecopie-Front": env.BELLECOPIE_FRONT_SECRET },
    }).then((r) => r.json());
    verifier("fiche", "onglet Corrigé IA présent", onglets.includes("Corrigé IA"), onglets.join(" | "));
    verifier("fiche", "onglet Discussions présent", onglets.some((t) => /Discussion/.test(t)));
    verifier("fiche", `onglet Prompt ${api.has_sujet ? "présent" : "absent"} (has_sujet=${api.has_sujet})`, onglets.includes("Prompt") === api.has_sujet);
    await page.getByRole("tab", { name: "Corrigé IA" }).click();
    await page.waitForURL(/doc=corrige/);
    const bascule = page.getByRole("group", { name: "Type de corrigé" });
    await bascule.getByRole("link", { name: /Guidé/ }).click();
    await page.waitForURL(/mode=guide/);
    verifier("fiche", "bascule Guidé → ?doc=corrige&mode=guide", /doc=corrige/.test(page.url()) && /mode=guide/.test(page.url()), page.url());
    await page.locator(".katex").first().waitFor({ timeout: 15000 }); // rendu côté client
    const replis = await page.locator("details").count();
    verifier("fiche", "en mode guidé, indications et solutions repliées", replis > 0, `${replis} <details>`);
    await page.screenshot({ path: join(preuves, "fiche-corrige-guide.png"), fullPage: true });
    if (api.has_sujet) {
      await page.getByRole("tab", { name: "Prompt" }).click();
      await page.waitForURL(/doc=prompt/);
      verifier("fiche", "onglet Prompt → ?doc=prompt", /doc=prompt/.test(page.url()), page.url());
      await page.screenshot({ path: join(preuves, "fiche-prompt.png"), fullPage: true });
    }
    await page.close();
  },

  // Figure SVG même origine : servie, typée, sans script, sous sa propre CSP.
  async figures(navigateur) {
    const ctx = await navigateur.newContext();
    const r = await ctx.request.get(`${WEB}${FIGURE}`);
    const corps = await r.text();
    const csp = r.headers()["content-security-policy"] ?? "";
    verifier("figures", "SVG servi en 200", r.status() === 200, String(r.status()));
    verifier("figures", "type image/svg+xml", (r.headers()["content-type"] ?? "").includes("image/svg+xml"));
    verifier("figures", "CSP propre, sans script", /default-src 'none'|script-src 'none'/.test(csp), csp);
    verifier("figures", "nosniff", r.headers()["x-content-type-options"] === "nosniff");
    verifier("figures", "aucun <script dans le SVG", corps.includes("<svg") && !/<script/i.test(corps));
    writeFileSync(join(preuves, "figure-entetes.json"), JSON.stringify(r.headers(), null, 2));
    await ctx.close();
  },

  // Pages retirées : redirection permanente vers leur remplaçante.
  async redirections(navigateur) {
    const ctx = await navigateur.newContext();
    for (const [depart, arrivee] of [
      ["/tarifs", "/soutenir"],
      ["/entrainement", "/epreuves"],
      ["/cgv", "/mentions-legales"],
    ]) {
      const r = await ctx.request.get(`${WEB}${depart}`, { maxRedirects: 0 });
      const cible = new URL(r.headers().location ?? "", WEB).pathname;
      verifier("redirections", `${depart} → ${arrivee} en 308`, r.status() === 308 && cible === arrivee, `${r.status()} ${cible}`);
    }
    await ctx.close();
  },

  // Téléphone : la copie tient dans la largeur de l'écran (pas de défilement horizontal).
  async telephone(navigateur) {
    const ctx = await navigateur.newContext({ viewport: { width: 375, height: 800 } });
    const page = await ctx.newPage();
    await page.goto(`${WEB}/epreuves/${SLUG}?doc=corrige&mode=brut`);
    await page.locator(".katex").first().waitFor({ timeout: 15000 });
    const { large, vue } = await page.evaluate(() => ({
      large: document.documentElement.scrollWidth,
      vue: window.innerWidth,
    }));
    verifier("telephone", "aucun défilement horizontal à 375 px", large <= vue, `largeur ${large} px pour ${vue} px visibles`);
    await page.screenshot({ path: join(preuves, "telephone-corrige.png"), fullPage: true });
    await ctx.close();
  },
};

const demandes = process.argv.slice(2);
const choisies = demandes.length ? demandes : Object.keys(parcours);
// Navigateur de la version de Playwright du projet ; sinon, un Chromium déjà présent
// (VERIFY_CHROMIUM=/chemin/vers/chrome), sans `playwright install`.
const navigateur = process.env.VERIFY_CHROMIUM
  ? await chromium.launch({ executablePath: process.env.VERIFY_CHROMIUM, args: ["--no-sandbox"] })
  : await chromium.launch();
try {
  for (const nom of choisies) {
    if (!parcours[nom]) throw new Error(`fonctionnalité inconnue : ${nom}`);
    try {
      await parcours[nom](navigateur);
    } catch (erreur) {
      verifier(nom, "parcours interrompu", false, String(erreur).split("\n")[0]);
    }
  }
} finally {
  await navigateur.close();
}
writeFileSync(join(preuves, "rapport.json"), JSON.stringify(rapport, null, 2));
const echecs = rapport.filter((l) => !l.ok).length;
console.log(`\n${rapport.length - echecs}/${rapport.length} constats ok. Preuves : ${preuves}`);
process.exit(echecs ? 1 : 0);
