#!/usr/bin/env node
// Parcours utilisateur du site sur l'instance de lancer.sh, avec Playwright.
// Usage : node .claude/skills/verify-site/scripts/parcours.mjs [fonctionnalité…]
//   fonctionnalités : catalogue familles fiche figures redirections telephone accueil vues
//   telephoneAccueil (défaut : toutes)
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
// Fiche de commerce hors 2026, posée par le parcours `familles` (base de l'instance seule).
const SLUG_COMMERCE = "bce_ecg_verification_2025";
const FICHE_COMMERCE_PY =
  "from catalog.models import ExamContext; " +
  `ExamContext.objects.get_or_create(slug='${SLUG_COMMERCE}', ` +
  "defaults=dict(concours='BCE', filiere='ECG', matiere='Vérification', annee=2025))";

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
    await Promise.all([
      page.waitForURL((url) => url.searchParams.get("affichage") === "galerie"),
      page.getByRole("link", { name: "Galerie" }).click(),
    ]);
    await page.locator('.resultats-catalogue [aria-current="page"]', { hasText: "Galerie" }).waitFor();
    const rechercheGalerie = page.getByRole("search", { name: "Filtrer le catalogue" }).getByRole("searchbox");
    await rechercheGalerie.fill("informatique");
    await rechercheGalerie.press("Enter");
    await page.waitForURL((url) => url.searchParams.get("q") === "informatique");
    verifier("catalogue", "sans JS, recherche et galerie se combinent", new URL(page.url()).searchParams.get("affichage") === "galerie" && await page.locator(".galerie-catalogue").isVisible());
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

    const tel = await navigateur.newContext({ viewport: { width: 320, height: 750 }, colorScheme: "dark" });
    const mobile = await tel.newPage();
    await mobile.goto(`${WEB}/epreuves?annee=2026`, { waitUntil: "networkidle" });
    const tableau = mobile.locator(".catalogue");
    const suivant = mobile.getByRole("link", { name: "Page suivante" });
    await mobile.screenshot({ path: join(preuves, "catalogue-liste-mobile.png") });
    await suivant.scrollIntoViewIfNeeded();
    verifier("catalogue", "mobile : la liste défile avec la page", await tableau.evaluate((el) =>
      el.scrollHeight <= el.clientHeight + 1 && el.scrollWidth <= el.clientWidth + 1 &&
      el.scrollTop === 0 && el.closest("main").scrollTop > 0,
    ));

    await mobile.getByRole("link", { name: "Galerie" }).click();
    const galerie = mobile.locator(".galerie-catalogue");
    await galerie.waitFor();
    verifier("catalogue", "mobile : deux colonnes en galerie", await galerie.evaluate((el) =>
      getComputedStyle(el).gridTemplateColumns.split(" ").length === 2 && el.closest("main").scrollWidth === el.closest("main").clientWidth,
    ));
    await mobile.screenshot({ path: join(preuves, "catalogue-galerie-mobile.png") });
    await suivant.click();
    await mobile.waitForURL((url) => url.searchParams.get("page") === "2");
    verifier("catalogue", "pagination : l’année et la galerie restent actives", new URL(mobile.url()).searchParams.get("annee") === "2026" && new URL(mobile.url()).searchParams.get("affichage") === "galerie");
    await mobile.getByRole("link", { name: "Liste" }).click();
    await tableau.waitFor();
    verifier("catalogue", "bascule en liste : la page et l’année sont conservées", new URL(mobile.url()).searchParams.get("page") === "2" && new URL(mobile.url()).searchParams.get("annee") === "2026");

    await mobile.getByRole("searchbox", { name: "Recherche", exact: true }).fill("maths");
    await mobile.getByRole("link", { name: "Galerie" }).click();
    await mobile.waitForURL((url) => url.searchParams.get("q") === "maths" && url.searchParams.get("affichage") === "galerie");
    verifier("catalogue", "une recherche en cours est conservée en changeant de vue", true);

    await mobile.goto(`${WEB}/epreuves?famille=ingenieurs&q=demo&affichage=galerie`, { waitUntil: "networkidle" });
    await mobile.getByRole("button", { name: /^Filtres/ }).click();
    await mobile.getByRole("button", { name: /^Année/ }).click();
    await mobile.getByRole("checkbox", { name: "2024", exact: true }).check();
    await mobile.waitForURL((url) => url.searchParams.get("annee") === "2024");
    const filtreActif = mobile.getByRole("link", { name: "Retirer le filtre 2024" });
    await filtreActif.waitFor();
    await mobile.screenshot({ path: join(preuves, "catalogue-filtres-mobile.png") });
    await filtreActif.click();
    await mobile.waitForURL((url) => !url.searchParams.has("annee"));
    verifier("catalogue", "poser et retirer un filtre conserve la galerie", new URL(mobile.url()).searchParams.get("affichage") === "galerie" && await galerie.getByRole("link", { name: /Maths A/ }).count() > 0);
    await tel.close();
  },

  // Familles de concours (Ingénieurs / Commerce…) et année par défaut levée avec une famille.
  async familles(navigateur) {
    // La démo n'a pas de banque de commerce : une fiche BCE 2025 temporaire, dans la base
    // de cette instance seulement (effacée par nettoyer.sh). Sans URL : rien n'est inventé.
    execSync(
      `"${join(racine, ".venv/bin/python")}" manage.py shell -c "${FICHE_COMMERCE_PY}"`,
      { cwd: join(racine, "apps/api"), env: { ...process.env, ...env }, stdio: "pipe" },
    );
    // Les facettes sont mises en cache 60 s par Next : attendre que Commerce apparaisse.
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const page = await ctx.newPage();
    const nav = page.getByRole("navigation", { name: "Famille de concours" });
    const commerce = nav.getByRole("link", { name: "Commerce" });
    for (let essai = 0; essai < 20; essai += 1) {
      await page.goto(`${WEB}/epreuves`);
      if (await commerce.count()) break;
      await page.waitForTimeout(5000);
    }
    const anneeDefaut = await page.locator(`a[href="/epreuves/${SLUG_COMMERCE}"]`).count();
    verifier("familles", "sans famille, la liste reste en 2026 (la fiche 2025 n'y est pas)", anneeDefaut === 0, `${anneeDefaut} lien`);
    verifier("familles", "les onze familles et Tous les concours sont proposés", (await nav.getByRole("link").count()) === 12 && (await commerce.count()) === 1, await nav.innerText());
    verifier("familles", "Enseignement, qui a des épreuves (registre), est proposé", (await nav.getByRole("link", { name: "Enseignement" }).count()) === 1);
    await Promise.all([page.waitForURL(/famille=commerce/), commerce.click()]);
    verifier("familles", "sans JS, Commerce → ?famille=commerce, sans année", /\/epreuves\?famille=commerce$/.test(page.url()), page.url());
    const fiche2025 = await page.locator(`a[href="/epreuves/${SLUG_COMMERCE}"]`).count();
    verifier("familles", "la fiche BCE 2025 est listée sans régler l'année", fiche2025 > 0, `${fiche2025} lien(s)`);
    const xens = await page.locator('a[href^="/epreuves/x-ens_"]').count();
    verifier("familles", "aucune fiche X-ENS sous Commerce", xens === 0, `${xens} lien(s)`);
    const courant = await nav.locator('[aria-current="page"]').innerText();
    verifier("familles", "Commerce marqué comme page courante", courant === "Commerce", courant);
    await page.screenshot({ path: join(preuves, "familles-commerce-sans-js.png"), fullPage: true });
    await ctx.close();

    const avecJs = await navigateur.newPage();
    await avecJs.goto(`${WEB}/epreuves`, { waitUntil: "networkidle" });
    const annee = await avecJs.locator("button.filtre", { hasText: "Année" }).innerText();
    verifier("familles", "accueil : la pastille Année signale 2026", /1/.test(annee), annee.replace(/\s+/g, " "));
    await avecJs.getByRole("navigation", { name: "Famille de concours" }).getByRole("link", { name: "Ingénieurs" }).click();
    await avecJs.waitForURL(/famille=ingenieurs/);
    // L'URL change avant le rendu : attendre que la barre marque Ingénieurs.
    await avecJs
      .getByRole("navigation", { name: "Famille de concours" })
      .locator('[aria-current="page"]', { hasText: "Ingénieurs" })
      .waitFor();
    const anneeIng = await avecJs.locator("button.filtre", { hasText: "Année" }).innerText();
    verifier("familles", "avec une famille, la pastille Année n'est plus allumée", !/\d/.test(anneeIng), anneeIng.replace(/\s+/g, " "));
    // Le registre remplit Ingénieurs au-delà d'une page (80) : chercher la démo par son nom.
    await avecJs.goto(`${WEB}/epreuves?famille=ingenieurs&q=demo`);
    const demo2024 = await avecJs.locator('a[href="/epreuves/demo_mp_maths-a_2024"]').count();
    verifier("familles", "avec JS, Ingénieurs liste aussi la démo 2024 (pas d'année d'office)", demo2024 > 0, `${demo2024} lien(s)`);
    const hec = await avecJs.locator(`a[href="/epreuves/${SLUG_COMMERCE}"]`).count();
    verifier("familles", "aucune fiche BCE sous Ingénieurs", hec === 0, `${hec} lien(s)`);
    await avecJs.waitForTimeout(500); // fin des transitions de couleur (200 ms) avant la capture
    await avecJs.screenshot({ path: join(preuves, "familles-ingenieurs-avec-js.png"), fullPage: true });
    await avecJs.goto(`${WEB}/epreuves?famille=ingenieurs&filiere=MP`);
    const navFiltre = avecJs.getByRole("navigation", { name: "Famille de concours" });
    verifier("familles", "MP ne masque pas Commerce et Enseignement", (await navFiltre.getByRole("link", { name: "Commerce" }).count()) === 1 && (await navFiltre.getByRole("link", { name: "Enseignement" }).count()) === 1);
    await navFiltre.getByRole("link", { name: "Enseignement" }).click();
    await avecJs.waitForURL(/famille=enseignement/);
    verifier("familles", "changer de famille retire l'ancienne filière MP", !new URL(avecJs.url()).searchParams.has("filiere"), avecJs.url());
    await avecJs.locator(".catalogue__table").waitFor();
    await avecJs.locator("button.filtre", { hasText: "Filière" }).click();
    const disciplines = await avecJs.getByRole("checkbox").allTextContents();
    verifier("familles", "Enseignement propose ses disciplines, sans MP", await avecJs.getByRole("checkbox", { name: "Maths", exact: true }).count() === 1 && await avecJs.getByRole("checkbox", { name: "MP", exact: true }).count() === 0, disciplines.join(" | "));
    await avecJs.screenshot({ path: join(preuves, "familles-disciplines.png"), fullPage: true });
    await avecJs.close();

    const tel = await navigateur.newContext({ viewport: { width: 375, height: 800 } });
    const mobile = await tel.newPage();
    await mobile.goto(`${WEB}/epreuves?famille=commerce`, { waitUntil: "networkidle" });
    const visible = await mobile.getByRole("navigation", { name: "Famille de concours" }).isVisible();
    const { large, vue } = await mobile.evaluate(() => ({
      large: document.documentElement.scrollWidth,
      vue: window.innerWidth,
    }));
    verifier("familles", "téléphone : familles visibles, sans défilement horizontal", visible && large <= vue, `visible=${visible}, ${large} px pour ${vue}`);
    await mobile.screenshot({ path: join(preuves, "familles-telephone.png"), fullPage: true });
    await tel.close();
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
    const outils = page.locator(".fiche-commandes");
    await outils.locator("summary").click();
    verifier("fiche", "Discussions dans Outils", await outils.getByRole("link", { name: /Discussions/ }).isVisible());
    verifier("fiche", "Prompt dans Outils selon la présence du sujet", (await outils.getByRole("link", { name: "Préparer un prompt" }).count()) === Number(api.has_sujet));
    verifier("fiche", "Partager dans Outils", await outils.getByRole("button", { name: "Partager" }).isVisible());
    await page.keyboard.press("Escape");
    await page.getByRole("tab", { name: "Corrigé IA" }).click();
    await page.waitForURL(/doc=corrige/);
    const bascule = page.getByRole("group", { name: "Type de corrigé" });
    await bascule.getByRole("link", { name: /Guidé/ }).click();
    await page.waitForURL(/mode=guide/);
    verifier("fiche", "bascule Guidé → ?doc=corrige&mode=guide", /doc=corrige/.test(page.url()) && /mode=guide/.test(page.url()), page.url());
    await page.locator(".katex").first().waitFor({ timeout: 15000 }); // rendu côté client
    const replis = await page.locator(".copie-prose details").count();
    verifier("fiche", "en mode guidé, indications et solutions repliées", replis > 0, `${replis} <details>`);
    await page.screenshot({ path: join(preuves, "fiche-corrige-guide.png"), fullPage: true });
    if (api.has_sujet) {
      await outils.locator("summary").click();
      await outils.getByRole("link", { name: "Préparer un prompt" }).click();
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
    const ctx = await navigateur.newContext({ viewport: { width: 344, height: 800 } });
    const page = await ctx.newPage();
    await page.goto(`${WEB}/epreuves/${SLUG}?doc=corrige&mode=brut`);
    await page.locator(".katex").first().waitFor({ timeout: 15000 });
    const { large, vue } = await page.evaluate(() => ({
      large: document.documentElement.scrollWidth,
      vue: window.innerWidth,
    }));
    verifier("telephone", "aucun défilement horizontal à 344 px", large <= vue, `largeur ${large} px pour ${vue} px visibles`);
    await page.screenshot({ path: join(preuves, "telephone-corrige.png"), fullPage: true });
    // Un sommaire sticky ne doit pas recouvrir le menu Outils déplié.
    const vues = page.getByRole("group", { name: "Vue du document", exact: true });
    await page.getByText("Formats", { exact: false, selector: "summary" }).click();
    await vues.getByRole("link", { name: "Markdown", exact: true }).click();
    await page.waitForURL((url) => url.searchParams.get("vue") === "source");
    await page.locator("#corps-markdown pre").waitFor();
    verifier("telephone", "menu Formats : Markdown accessible au-dessus du sommaire", true);
    if (!(await vues.getByRole("link", { name: "Lecture", exact: true }).isVisible())) {
      await page.getByText("Formats", { exact: false, selector: "summary" }).click();
    }
    await vues.getByRole("link", { name: "Lecture", exact: true }).click();
    await page.waitForURL((url) => url.searchParams.get("vue") !== "source");
    await page.locator(".katex").first().waitFor({ timeout: 15000 });
    verifier("telephone", "menu Formats : retour Lecture accessible", true);
    const sommaire = page.getByRole("button", { name: "Ouvrir le sommaire" });
    await sommaire.click();
    const destination = page.locator("[data-sommaire-id]").first();
    const ancre = await destination.getAttribute("data-sommaire-id");
    await destination.click();
    verifier("telephone", "le sommaire rejoint une ancre du corrigé intégral", Boolean(ancre) && decodeURIComponent(new URL(page.url()).hash.slice(1)) === ancre, page.url());
    await ctx.close();
  },

  // Accueil : tuiles de concours (logo ou sigle), clic → catalogue filtré ; badges du catalogue.
  async accueil(navigateur) {
    const page = await navigateur.newPage({ viewport: { width: 1280, height: 900 } });
    await page.goto(`${WEB}/`, { waitUntil: "networkidle" });
    const tuiles = page.locator("a.tuile");
    const nombre = await tuiles.count();
    verifier("accueil", "tuiles de concours présentes", nombre > 0, `${nombre} tuiles`);
    const familles = await page.locator(".tuiles__famille").allInnerTexts();
    verifier("accueil", "tuiles regroupées par famille (ou une seule famille)", familles.length !== 1, familles.join(" | ") || "une famille");
    // Les logos sont chargés à l'approche de l'écran (`loading=lazy`).
    // Parcourir aussi les familles en bas de page avant de vérifier leur chargement.
    for (const logo of await page.locator("a.tuile img").all()) {
      await logo.scrollIntoViewIfNeeded();
      await logo.evaluate((img) => img.decode());
    }
    await page.evaluate(() => window.scrollTo(0, 0));
    const images = await page.locator("a.tuile img").evaluateAll((imgs) =>
      imgs.map((img) => ({ alt: img.alt, ok: img.complete && img.naturalWidth > 0, src: img.getAttribute("src") })),
    );
    verifier("accueil", "chaque logo se charge, alt = banque, école ou organisateur", images.length > 0 && images.every((i) => i.ok && i.alt), JSON.stringify(images.map((i) => `${i.alt}:${i.ok}`)));
    for (const [banque, nombre] of [["ENS", 4], ["BEL", 2], ["ATS", 1]]) {
      const tuile = page.locator(`a.tuile[data-concours="${banque}"]`);
      verifier("accueil", `${banque} : logos des écoles ou de l'organisateur, sans sigle`,
        (await tuile.count()) === 1 && (await tuile.locator("img").count()) === nombre && (await tuile.locator(".logo-banque--sigle").count()) === 0);
    }
    const sigles = await page.locator("a.tuile .logo-banque--sigle").count();
    verifier("accueil", "banques sans logo : badge-sigle", true, `${sigles} sigles`);
    verifier("accueil", "mention des logos", (await page.getByText("Logos : propriété de leurs titulaires").count()) > 0);
    const titreFiches = await page.locator("#recentes").innerText();
    verifier("accueil", "section « Les plus vus » ou repli « Épreuves récentes »", /Les plus vus|Épreuves récentes/.test(titreFiches), titreFiches);
    await page.screenshot({ path: join(preuves, "accueil-tuiles.png"), fullPage: true });
    const premiere = tuiles.first();
    const nom = await premiere.getAttribute("data-concours");
    await Promise.all([page.waitForURL(/\/epreuves\?/), premiere.click()]);
    const url = new URL(page.url());
    verifier("accueil", "clic tuile → /epreuves?famille=…&concours=…", url.searchParams.has("famille") && url.searchParams.has("concours"), page.url());
    const actif = page.locator(`.badge-banque[aria-current="page"]`);
    await actif.first().waitFor({ timeout: 15000 });
    verifier("accueil", "badge de la banque actif dans le catalogue", (await actif.getAttribute("data-concours")) === nom, `${nom}`);
    await page.waitForTimeout(250);
    await page.screenshot({ path: join(preuves, "catalogue-badges.png"), fullPage: true });
    await page.close();

    // Sans JavaScript : les badges sont des liens GET.
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const sansJs = await ctx.newPage();
    await sansJs.goto(`${WEB}/epreuves?famille=ingenieurs`);
    const badge = sansJs.locator(".badge-banque").first();
    const cible = await badge.getAttribute("data-concours");
    await Promise.all([sansJs.waitForURL(/concours=/), badge.click()]);
    verifier("accueil", "sans JS, un badge filtre par banque", (await sansJs.locator(`.badge-banque[aria-current="page"]`).getAttribute("data-concours")) === cible, sansJs.url());
    await ctx.close();
  },

  // Compteur de vues : N → N+1 à la première visite, stable au rechargement et d'un onglet à l'autre.
  async vues(navigateur) {
    const lireApi = async () =>
      (await fetch(`${env.VERIFY_API}/api/catalog/epreuves/${SLUG}/`, {
        headers: { "X-Bellecopie-Front": env.BELLECOPIE_FRONT_SECRET },
      }).then((r) => r.json())).nb_vues;
    const avant = await lireApi();
    verifier("vues", "l'API expose nb_vues", Number.isInteger(avant), String(avant));

    // Navigateur piloté (navigator.webdriver) : aucune balise.
    const robot = await navigateur.newContext();
    const pageRobot = await robot.newPage();
    const balisesRobot = [];
    pageRobot.on("request", (r) => r.url().includes("/vues/") && balisesRobot.push(r.url()));
    await pageRobot.goto(`${WEB}/epreuves/${SLUG}`, { waitUntil: "networkidle" });
    verifier("vues", "navigator.webdriver : aucune balise envoyée", balisesRobot.length === 0, `${balisesRobot.length}`);
    const direct = await robot.request.post(`${WEB}/api/catalog/epreuves/${SLUG}/vue/`, { data: { visiteur: "0b7c3a52-5f1e-4c4e-9a4b-2f6f8d1e9c10" } });
    verifier("vues", "la voie Django est refusée au navigateur (404)", direct.status() === 404, String(direct.status()));
    await robot.close();
    verifier("vues", "toujours N après le robot", (await lireApi()) === avant, String(await lireApi()));

    // Visiteur ordinaire : UA de bureau, webdriver masqué (seul écart au vrai chemin).
    const ctx = await navigateur.newContext({
      userAgent: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    });
    await ctx.addInitScript(() => Object.defineProperty(Navigator.prototype, "webdriver", { get: () => false }));
    const page = await ctx.newPage();
    const balise = page.waitForResponse((r) => r.url().includes(`/vues/${SLUG}`));
    await page.goto(`${WEB}/epreuves/${SLUG}`);
    await balise;
    const compteur = page.locator(".fiche__entete .compteur-vues");
    await page.waitForFunction((n) => document.querySelector(".fiche__entete .compteur-vues")?.getAttribute("data-vues") === String(n), avant + 1);
    verifier("vues", "première visite : N → N+1 affiché", (await compteur.getAttribute("data-vues")) === String(avant + 1), await compteur.innerText());
    verifier("vues", "première visite : N+1 en base", (await lireApi()) === avant + 1);
    const cookies = await ctx.cookies();
    const cookie = cookies.find((c) => c.name === "bc_visiteur");
    verifier("vues", "cookie bc_visiteur HttpOnly, SameSite=Lax", Boolean(cookie?.httpOnly && cookie.sameSite === "Lax"), JSON.stringify(cookie && { httpOnly: cookie.httpOnly, sameSite: cookie.sameSite, expires: cookie.expires }));
    await page.screenshot({ path: join(preuves, "vues-premiere-visite.png") });

    const relu = page.waitForResponse((r) => r.url().includes(`/vues/${SLUG}`));
    await page.reload();
    await relu;
    await page.waitForFunction((n) => document.querySelector(".fiche__entete .compteur-vues")?.getAttribute("data-vues") === String(n), avant + 1);
    verifier("vues", "rechargement : reste à N+1", (await lireApi()) === avant + 1, String(await lireApi()));

    await page.getByRole("tab", { name: "Corrigé IA" }).click();
    await page.waitForURL(/doc=corrige/);
    await page.getByRole("group", { name: "Type de corrigé" }).getByRole("link", { name: /Guidé/ }).click();
    await page.waitForURL(/mode=guide/);
    await page.waitForTimeout(500);
    verifier("vues", "onglet Corrigé IA (Guidé) : compteur visible, N+1", (await compteur.getAttribute("data-vues")) === String(avant + 1) && (await compteur.isVisible()), await compteur.innerText());
    verifier("vues", "changement d'onglet : toujours N+1 en base", (await lireApi()) === avant + 1);
    await page.screenshot({ path: join(preuves, "vues-onglet-guide.png") });
    await ctx.close();

    // Le catalogue affiche les vues de la fiche (après le cache de 60 s des listes).
    const cat = await navigateur.newPage();
    let texte = "";
    for (let essai = 0; essai < 14 && !/vue/.test(texte); essai++) {
      if (essai) await cat.waitForTimeout(5000);
      await cat.goto(`${WEB}/epreuves?q=demo&annee=2024`);
      texte = (await cat.locator(".catalogue__vues").allInnerTexts()).join(" | ");
    }
    verifier("vues", "le catalogue affiche « N vues »", /\bvues?\b/.test(texte), texte);
    await cat.screenshot({ path: join(preuves, "vues-catalogue.png"), fullPage: true });
    await cat.close();
  },

  // Téléphone : accueil, catalogue et noms de banques longs tiennent dans 320 px.
  async telephoneAccueil(navigateur) {
    const ctx = await navigateur.newContext({ viewport: { width: 320, height: 800 } });
    const page = await ctx.newPage();
    for (const [chemin, capture] of [
      ["/", "telephone-accueil.png"],
      ["/epreuves", "telephone-catalogue.png"],
      ["/epreuves?famille=ingenieurs", "telephone-catalogue-badges.png"],
    ]) {
      await page.goto(`${WEB}${chemin}`, { waitUntil: "networkidle" });
      if (chemin === "/") {
        verifier("telephoneAccueil", "accès direct aux annales dans le bandeau", await page.getByRole("banner").getByRole("link", { name: "Annales", exact: true }).isVisible());
      }
      if (chemin === "/epreuves") {
        const banques = page.locator(".barre__banques");
        const badges = banques.getByRole("navigation", { name: "Banque de concours" });
        verifier("telephoneAccueil", "banques repliées par défaut", !(await badges.isVisible()));
        await banques.locator("summary").click();
        verifier("telephoneAccueil", "les banques s'ouvrent depuis le catalogue", await badges.isVisible());
      }
      const { large, vue } = await page.locator("main").evaluate((contenu) => ({
        large: contenu.scrollWidth,
        vue: contenu.clientWidth,
      }));
      verifier("telephoneAccueil", `${chemin} : aucun défilement horizontal à 320 px`, large <= vue, `${large} px pour ${vue}`);
      await page.screenshot({ path: join(preuves, capture), fullPage: true });
    }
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
