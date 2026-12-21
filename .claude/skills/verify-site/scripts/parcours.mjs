#!/usr/bin/env node
// Parcours utilisateur du site sur l'instance de lancer.sh, avec Playwright.
// Usage : node .claude/skills/verify-site/scripts/parcours.mjs [fonctionnalité…]
//   fonctionnalités : catalogue familles fiche figures redirections telephone accueil
//   telephoneAccueil theme (défaut : toutes)
// Preuves : data/generated/verification/<horodatage>/ (captures + rapport.json).
import { execSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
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
// Liens de contribution (contrat de `apps/web/src/lib/github.ts` et du dépôt public).
const DEPOT = "https://github.com/knoel99/corriges-concours";
const SITE = "https://sujet-corriges.ai";
const enc = encodeURIComponent;
const hrefErreur = (slug, document) =>
  `${DEPOT}/issues/new?template=erreur.yml&title=${enc(`[erreur] ${slug}`)}&epreuve=${enc(slug)}` +
  `&lien=${enc(`${SITE}/epreuves/${slug}`)}&document=${enc(document)}`;
const hrefCorrige = (slug) =>
  `${DEPOT}/issues/new?template=corrige.yml&title=${enc(`[corrigé] ${slug}`)}&epreuve=${enc(slug)}` +
  `&lien=${enc(`${SITE}/epreuves/${slug}`)}`;
const hrefContributions = (slug) => `${DEPOT}/issues?q=${enc(slug)}`;
// Révision publiée de la démo, posée le temps du parcours `fiche` dans le store local
// de l'instance (`<dépôt>/data`) : la fiche en tire le lien d'édition directe.
const DOSSIER_DEMO = "2024/demo/demo_mp_maths-a_2024";
const META_DEMO = join(racine, "data/corriges", SLUG, "meta.json");
// Fiche de commerce hors 2026, posée par le parcours `familles` (base de l'instance seule).
const SLUG_COMMERCE = "bce_ecg_verification_2025";
const FICHE_COMMERCE_PY =
  "from catalog.models import ExamContext; " +
  `ExamContext.objects.get_or_create(slug='${SLUG_COMMERCE}', ` +
  "defaults=dict(concours='BCE', filiere='ECG', matiere='Vérification', annee=2025))";
// Fiche à copie seule (ancienne copie IA d'un corrigé, sans corrigé publié), posée par `fiche`
// sous la forme de la prod : une ligne en base et sa variante enregistrée dans le store
// (`cles_copies`, fichier sous `<dépôt>/data/copies/…`).
const SLUG_COPIE = "x-ens_pc_verification-copie_2025";
const CLE_COPIE = "copies/x-ens/pc/verification-copie/2025/opus.md";
const FICHIER_COPIE = join(racine, "data", CLE_COPIE);
const FICHE_COPIE_PY =
  "from catalog.models import ExamContext, GeneratedCopy; " +
  `ep, _ = ExamContext.objects.update_or_create(slug='${SLUG_COPIE}', ` +
  `defaults=dict(concours='X-ENS', filiere='PC', matiere='Vérification', annee=2025, cles_copies=['${CLE_COPIE}'])); ` +
  "GeneratedCopy.objects.get_or_create(epreuve=ep, provider='opus', nature='copie', " +
  "defaults=dict(model='claude-opus-4-8', avec_rapport_jury=True, contenu='## Question 1\\n\\nRéponse.'))";
// Lien de don de l'instance (`VERIFY_LIEN_DON` au lancement), absent par défaut comme en prod.
const DON = env.BELLECOPIE_LIEN_DON || null;

// Écrit dans la base de cette instance seulement (effacée par nettoyer.sh).
const semer = (py) =>
  execSync(`"${join(racine, ".venv/bin/python")}" manage.py shell -c "${py}"`, {
    cwd: join(racine, "apps/api"),
    env: { ...process.env, ...env },
    stdio: "pipe",
  });

const lireApi = (chemin) =>
  fetch(`${env.VERIFY_API}${chemin}`, { headers: { "X-Bellecopie-Front": env.BELLECOPIE_FRONT_SECRET } }).then((r) => r.json());

const { chromium, devices } = createRequire(join(racine, "apps/web/package.json"))("playwright");
const horodatage = new Date().toISOString().replace(/[:.]/g, "-");
const preuves = join(racine, "data/generated/verification", horodatage);
mkdirSync(preuves, { recursive: true });

const rapport = [];
function verifier(fonction, constat, ok, detail = "") {
  rapport.push({ fonction, constat, ok, detail });
  console.log(`${ok ? "ok" : "KO"} [${fonction}] ${constat}${detail ? ` — ${detail}` : ""}`);
}

async function parcoursFiche(navigateur) {
  const page = await navigateur.newPage();
  await page.goto(`${WEB}/epreuves/${SLUG}`);
  // Navigation entre documents : de vrais liens dans un <nav>, plus de rôles ARIA d'onglets.
  const documents = page.getByRole("navigation", { name: "Documents de l'épreuve" });
  const liens = await documents.getByRole("link").allInnerTexts();
  // L'entrée Prompt suit la présence du sujet (la démo n'en a pas : features/fiche.md).
  const api = await lireApi(`/api/catalog/epreuves/${SLUG}/`);
  verifier("fiche", "navigation des documents : liens, Corrigé IA courant, plus de role=tab",
    liens.includes("Corrigé IA") && (await page.getByRole("tab").count()) === 0 && (await page.getByRole("tablist").count()) === 0 &&
    (await documents.locator('[aria-current="page"]').innerText()) === "Corrigé IA", liens.join(" | "));
  verifier("fiche", "Prompt dans la navigation selon la présence du sujet", (await documents.getByRole("link", { name: "Prompt" }).count()) === Number(api.has_sujet));
  // Fil d'Ariane : Annales › Famille › Concours › Filière, chaque niveau vers le catalogue filtré.
  const ariane = page.getByRole("navigation", { name: "Fil d'Ariane" }).getByRole("link");
  const niveaux = await ariane.evaluateAll((a) => a.map((l) => [l.textContent, l.getAttribute("href")]));
  verifier("fiche", "fil d'Ariane Annales › Ingénieurs › Démo › MP, liens filtrés",
    JSON.stringify(niveaux) === JSON.stringify([
      ["Annales corrigées", "/epreuves"],
      ["Ingénieurs", "/epreuves?famille=ingenieurs"],
      ["Démo", "/epreuves?famille=ingenieurs&concours=D%C3%A9mo"],
      ["MP", "/epreuves?famille=ingenieurs&concours=D%C3%A9mo&filiere=MP"],
    ]), JSON.stringify(niveaux));
  verifier("fiche", "ligne de critères : concours, filière, session, documents",
    (await page.locator(".fiche__criteres dt").allInnerTexts()).join("|") === "Concours|Filière|Session|Documents");
  // Épreuves similaires : cartes de la même banque et filière.
  const similaires = page.getByRole("list", { name: "Épreuves similaires" }).locator("a.carte-epreuve");
  const proches = await similaires.evaluateAll((a) => a.map((l) => l.dataset.slug));
  verifier("fiche", "épreuves similaires en cartes, même banque et filière, sans la fiche elle-même",
    proches.length > 0 && proches.every((s) => s.startsWith("demo_mp_") && s !== SLUG), proches.join(" "));
  // Encadré d'actions toujours visible : pas de menu Outils à déplier.
  const outils = page.getByRole("group", { name: "Actions sur l'épreuve" });
  verifier("fiche", "encadré d'actions visible, sans menu Outils", await outils.isVisible() && (await page.getByText("Outils", { exact: true }).count()) === 0);
  verifier("fiche", "Partager dans l'encadré", await outils.getByRole("button", { name: "Partager" }).isVisible());
  verifier("fiche", "plus de Discussions ni de compte", (await outils.getByRole("link", { name: /Discussions|Connexion/ }).count()) === 0);
  const signaler = outils.getByRole("link", { name: "Signaler une erreur" });
  verifier("fiche", "corrigé brut par défaut : Signaler une erreur → erreur.yml (Corrigé brut)",
    (await signaler.getAttribute("href")) === hrefErreur(SLUG, "Corrigé brut"), await signaler.getAttribute("href"));
  const contributions = outils.getByRole("link", { name: "Contributions sur GitHub" });
  verifier("fiche", "Contributions sur GitHub → recherche par slug", (await contributions.getAttribute("href")) === hrefContributions(SLUG), await contributions.getAttribute("href"));
  verifier("fiche", "corrigé publié : pas de « Proposer un corrigé »", (await outils.getByRole("link", { name: "Proposer un corrigé" }).count()) === 0);
  await documents.getByRole("link", { name: "Corrigé IA" }).click();
  await page.waitForURL(/doc=corrige/);
  const bascule = page.getByRole("group", { name: "Type de corrigé" });
  await bascule.getByRole("link", { name: /Guidé/ }).click();
  await page.waitForURL(/mode=guide/);
  verifier("fiche", "bascule Guidé → ?doc=corrige&mode=guide", /doc=corrige/.test(page.url()) && /mode=guide/.test(page.url()), page.url());
  await page.locator(".katex").first().waitFor({ timeout: 15000 }); // rendu côté client
  const replis = await page.locator(".copie-prose details").count();
  verifier("fiche", "en mode guidé, indications et solutions repliées", replis > 0, `${replis} <details>`);
  const tableau = page.locator(".copie-prose table").first();
  verifier("fiche", "tableau des modèles rendu en <table> (Rôle… Modifications, lien « voir le diff »)",
    (await tableau.count()) === 1 && (await tableau.locator("th").first().innerText()).trim() === "Rôle" &&
      (await tableau.getByRole("link", { name: "voir le diff" }).count()) === 1);
  verifier("fiche", "plus de sélection de blocs ni de lien Commenter",
    (await page.locator(".copie-prose [data-bloc], .copie-prose a.ancre-commentaire").count()) === 0);
  verifier("fiche", "mode guidé : Signaler une erreur → erreur.yml (Corrigé guidé)",
    (await signaler.getAttribute("href")) === hrefErreur(SLUG, "Corrigé guidé"), await signaler.getAttribute("href"));
  await page.screenshot({ path: join(preuves, "fiche-corrige-guide.png"), fullPage: true });
  if (api.has_sujet) {
    await documents.getByRole("link", { name: "Prompt" }).click();
    await page.waitForURL(/doc=prompt/);
    verifier("fiche", "Prompt → ?doc=prompt", /doc=prompt/.test(page.url()), page.url());
    await page.screenshot({ path: join(preuves, "fiche-prompt.png"), fullPage: true });
  }
  await page.close();

  // Sans JavaScript : le HTML serveur porte les liens GitHub et le texte du corrigé (formules en LaTeX),
  // lisible par les robots d'indexation et les agents IA ; KaTeX reste au navigateur (coût serveur).
  const cache = { includeHidden: true };
  const ctx = await navigateur.newContext({ javaScriptEnabled: false });
  const sansJs = await ctx.newPage();
  const reponse = await sansJs.goto(`${WEB}/epreuves/${SLUG}?doc=corrige&mode=guide`);
  const html = await reponse.text();
  verifier("fiche", "sans JS, Signaler une erreur est dans le HTML", await sansJs.locator(`a[href="${hrefErreur(SLUG, "Corrigé guidé")}"]`).count() === 1);
  verifier("fiche", "le HTML serveur porte les formules en LaTeX, sans rendu KaTeX",
    html.includes('class="language-math') && !html.includes('class="katex"'));
  verifier("fiche", "sans JS, l'article du corrigé a du texte et des <details> repliés",
    (await sansJs.locator(".copie-prose").innerText()).trim().length > 200 && (await sansJs.locator(".copie-prose details").count()) > 0);
  // KaTeX, unified et htmlCopie tournent sur le serveur seulement :
  // aucun script listé par le HTML de la fiche ne les contient (même sur l'onglet Sujet).
  const scripts = async (chemin) => {
    const page = await (await ctx.request.get(`${WEB}${chemin}`)).text();
    const srcs = [...page.matchAll(/<script[^>]+src="([^"]+)"/g)].map((m) => m[1]);
    const lourds = [];
    for (const src of srcs) {
      if (/KaTeX parse error/.test(await (await ctx.request.get(new URL(src, WEB).href)).text())) lourds.push(src);
    }
    return { srcs, lourds };
  };
  const initiaux = await scripts(`/epreuves/${SLUG}?doc=sujet`);
  verifier("fiche", "KaTeX n'est dans aucun script initial de la fiche",
    initiaux.srcs.length > 0 && initiaux.lourds.length === 0, `${initiaux.srcs.length} scripts ; avec KaTeX : ${initiaux.lourds.join(" ") || "aucun"}`);

  // Fiche sans corrigé ni copie (lue dans l'instantané) : formulaire corrige.yml, rien à signaler.
  const { fiches } = await lireApi("/api/catalog/instantane/");
  const sans = fiches.find((f) => f.sujet && !f.corrige_brut && !f.corrige_guide && !f.copie_ia && f.concours !== "Démo");
  if (sans) {
    await sansJs.goto(`${WEB}/epreuves/${sans.slug}`);
    const proposer = sansJs.getByRole("link", { name: "Proposer un corrigé", ...cache });
    verifier("fiche", "sans corrigé : Proposer un corrigé → corrige.yml", (await proposer.getAttribute("href")) === hrefCorrige(sans.slug), `${sans.slug} ${await proposer.getAttribute("href")}`);
    verifier("fiche", "sans corrigé : ni Signaler ni Proposer une correction",
      (await sansJs.getByRole("link", { name: /Signaler une erreur|Proposer une correction/, ...cache }).count()) === 0);
    // Page indexable : JSON-LD BreadcrumbList complet, du catalogue jusqu'à la fiche.
    const ld = (await sansJs.locator('script[type="application/ld+json"]').allTextContents()).map((t) => JSON.parse(t))
      .find((d) => d["@type"] === "BreadcrumbList");
    const noms = ld?.itemListElement.map((n) => n.name) ?? [];
    verifier("fiche", "JSON-LD BreadcrumbList : Annales, famille, concours, filière, puis la fiche",
      noms.length === 5 && noms[0] === "Annales corrigées" && noms[4] === `${sans.matiere_libelle} ${sans.annee}` &&
      ld.itemListElement.every((n, i) => n.position === i + 1 && n.item.startsWith("https://")), JSON.stringify(noms));
  } else {
    verifier("fiche", "une fiche sans corrigé ni copie existe dans la base", false);
  }

  // Fiche à copie seule (posée par `fiche`) : sa variante s'affiche, on peut signaler une erreur
  // (document « Autre ») et proposer un corrigé.
  await sansJs.goto(`${WEB}/epreuves/${SLUG_COPIE}`);
  verifier("fiche", "copie seule : la variante enregistrée s'affiche (source Markdown dans le HTML)",
    (await sansJs.locator("#corps-markdown").count()) === 1);
  const ongletsCopie = await sansJs.getByRole("navigation", { name: "Documents de l'épreuve" }).getByRole("link").allInnerTexts();
  verifier("fiche", "copie seule : lien Corrigé IA, sans badge « Rédigé par IA, non vérifié »",
    ongletsCopie.includes("Corrigé IA") && (await sansJs.locator('[data-badge="redige-ia"], .badge-ia').count()) === 0, ongletsCopie.join(" | "));
  const signalerCopie = sansJs.getByRole("link", { name: "Signaler une erreur", ...cache });
  verifier("fiche", "copie seule : Signaler une erreur → erreur.yml (Autre)",
    (await signalerCopie.getAttribute("href")) === hrefErreur(SLUG_COPIE, "Autre"), await signalerCopie.getAttribute("href"));
  verifier("fiche", "copie seule : Proposer un corrigé → corrige.yml",
    (await sansJs.getByRole("link", { name: "Proposer un corrigé", ...cache }).getAttribute("href")) === hrefCorrige(SLUG_COPIE));

  // Le proxy ne relaie au navigateur que la lecture des documents du store.
  const ecriture = await ctx.request.post(`${WEB}/api/catalog/documents/x.pdf`, { data: {} });
  verifier("fiche", "POST /api/catalog/documents/… refusé par le proxy (405)", ecriture.status() === 405, String(ecriture.status()));
  for (const chemin of ["/api/catalog/epreuves/", "/api/catalog/instantane/", `/api/catalog/epreuves/${SLUG}/`]) {
    const ferme = await ctx.request.get(`${WEB}${chemin}`, { maxRedirects: 0 });
    verifier("fiche", `GET ${chemin} fermé au navigateur (404)`, ferme.status() === 404, String(ferme.status()));
  }

  // Révision publiée (meta.json posé par `fiche`) : édition directe du fichier du mode affiché.
  // La fiche est mise en cache 60 s par Next : on relit jusqu'à voir le lien.
  const edition = sansJs.getByRole("link", { name: "Proposer une correction", ...cache });
  for (let essai = 0; essai < 16; essai += 1) {
    await sansJs.goto(`${WEB}/epreuves/${SLUG}?doc=corrige&mode=guide`);
    if (await edition.count()) break;
    await sansJs.waitForTimeout(5000);
  }
  const attendu = `${DEPOT}/edit/master/${DOSSIER_DEMO}/guide.md`;
  verifier("fiche", "révision publiée : Proposer une correction → edit/master/<dossier>/guide.md", (await edition.getAttribute("href").catch(() => null)) === attendu, String(await edition.getAttribute("href").catch(() => null)));
  const historique = sansJs.getByRole("link", { name: "Historique sur GitHub", ...cache });
  const hrefHistorique = await historique.getAttribute("href").catch(() => null);
  verifier("fiche", "révision publiée : Historique sur GitHub → commits/master/<dossier>, date affichée",
    hrefHistorique === `${DEPOT}/commits/master/${DOSSIER_DEMO}` && (await sansJs.locator('time[datetime="2026-11-21"]').count()) === 1,
    String(hrefHistorique));
  await ctx.close();
}

const parcours = {
  // Page de résultats : recherche du bandeau, liste plate, tri, pagination, filtres en brouillon.
  async catalogue(navigateur) {
    const cartes = (page) => page.locator(".cartes-epreuves a.carte-epreuve");
    const slugsDe = (page) => cartes(page).evaluateAll((liens) => liens.map((a) => a.dataset.slug));
    const anneesDe = (page) => page.locator(".carte-epreuve__meta").evaluateAll((metas) =>
      metas.map((m) => Number(/(\d{4})\s*$/.exec(m.textContent ?? "")?.[1])));

    // Sans JavaScript : la recherche de l'accueil mène au catalogue, celle du bandeau garde les filtres.
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const page = await ctx.newPage();
    await page.goto(`${WEB}/`);
    const champ = page.getByRole("search", { name: "Rechercher une épreuve" }).locator('input[name="q"]').first();
    await champ.fill("maths");
    await Promise.all([page.waitForURL(/\/epreuves\?q=maths/), champ.press("Enter")]);
    verifier("catalogue", "recherche sans JS → /epreuves?q=maths", page.url().includes("/epreuves?q=maths"), page.url());
    const pucesSessions = await page.locator(".tuiles-sessions a.puce-epreuve").count();
    verifier("catalogue", "sans JS, vue Sessions par défaut : les fiches trouvées sont des puces-liens",
      pucesSessions > 0 && (await cartes(page).count()) === 0, `${pucesSessions} puces`);
    const ordreVues = await page.getByRole("navigation", { name: "Affichage des résultats" }).getByRole("link").allInnerTexts();
    verifier("catalogue", "bascule Sessions | Grille | Liste, Sessions courante",
      ordreVues.join("|") === "Sessions|Grille|Liste" &&
      (await page.getByRole("navigation", { name: "Affichage des résultats" }).locator('[aria-current="page"]').innerText()) === "Sessions",
      ordreVues.join(" | "));
    verifier("catalogue", "une seule recherche : celle du bandeau, aucune dans la page",
      (await page.locator("main").getByRole("search").count()) === 0);
    await page.screenshot({ path: join(preuves, "catalogue-sans-js.png"), fullPage: true });
    await Promise.all([
      page.waitForURL((url) => url.searchParams.get("affichage") === "grille"),
      page.getByRole("link", { name: "Grille", exact: true }).click(),
    ]);
    await champ.fill("informatique");
    await Promise.all([page.waitForURL((url) => url.searchParams.get("q") === "informatique"), champ.press("Enter")]);
    verifier("catalogue", "sans JS, la recherche du bandeau garde la vue Grille",
      new URL(page.url()).searchParams.get("affichage") === "grille" && (await cartes(page).count()) > 0, page.url());
    // Les anciennes adresses de la vue Sessions mènent à l'adresse nue (redirection permanente).
    for (const ancienne of ["galerie", "sessions"]) {
      const reponse = await page.goto(`${WEB}/epreuves?q=informatique&affichage=${ancienne}`);
      verifier("catalogue", `?affichage=${ancienne} → adresse sans affichage, vue Sessions (308)`,
        !new URL(page.url()).searchParams.has("affichage") && reponse?.request().redirectedFrom()?.url().includes(`affichage=${ancienne}`) &&
        await page.locator(".tuiles-sessions").isVisible(), page.url());
    }

    // Vue Sessions : une tuile par concours · filière · session, épreuves en puces sans rien répéter.
    await page.goto(`${WEB}/epreuves?famille=ingenieurs`);
    const tuiles = await page.locator(".tuile-session").evaluateAll((sections) => sections.map((s) => ({
      entete: s.querySelector(".tuile-session__titre").textContent.trim(),
      concours: s.querySelector(".tuile-session__titre").firstChild.textContent.trim(),
      session: s.querySelector(".tuile-session__titre strong").textContent.trim(),
      puces: [...s.querySelectorAll(".puce-epreuve")].map((a) => a.textContent.trim()),
    })));
    const nombreSessions = await page.locator(".resultats-catalogue__nombre").innerText();
    verifier("catalogue", "vue Sessions : chaque tuile a un en-tête unique « concours · filière · session »",
      tuiles.length > 1 && new Set(tuiles.map((t) => t.entete)).size === tuiles.length && tuiles.every((t) => t.puces.length > 0) &&
      / épreuves? en \d+ sessions?$/.test(nombreSessions), `${tuiles.length} tuiles ; ${nombreSessions} ; ${tuiles.slice(0, 2).map((t) => t.entete).join(" | ")}`);
    verifier("catalogue", "vue Sessions : aucune puce ne répète le concours ni la session",
      tuiles.every((t) => t.puces.every((p) => !p.includes(t.concours) && !p.includes(t.session))),
      tuiles.slice(0, 2).map((t) => t.puces.join(", ")).join(" / "));
    await page.screenshot({ path: join(preuves, "catalogue-sessions-bureau.png") });
    const puce = page.locator(".tuile-session a.puce-epreuve").first();
    const cibleSlug = await puce.getAttribute("data-slug");
    await Promise.all([page.waitForURL((url) => url.pathname === `/epreuves/${cibleSlug}`), puce.click()]);
    verifier("catalogue", "vue Sessions : un clic sur une puce ouvre la fiche", true, page.url());
    await page.goto(`${WEB}/epreuves?famille=ingenieurs&concours=CCINP`);
    verifier("catalogue", "vue Sessions filtrée sur un concours : pas de logo de banque",
      (await page.locator(".tuile-session").count()) > 0 && (await page.locator(".tuiles-sessions .logo-banque").count()) === 0);

    // Recherche multi-mots, accents et tirets repliés.
    await page.goto(`${WEB}/epreuves?affichage=grille&q=${encodeURIComponent("centrale physique")}`);
    const metas = await page.locator(".carte-epreuve__banque-nom").allInnerTexts();
    const titres = await page.locator(".carte-epreuve__titre").allInnerTexts();
    verifier("catalogue", "« centrale physique » : des épreuves de physique de Centrale-Supélec, et elles seules",
      metas.length > 0 && metas.every((m) => m === "Centrale-Supélec") && titres.every((t) => /physique/i.test(t)),
      `${metas.length} cartes : ${titres.slice(0, 3).join(", ")}`);
    await page.goto(`${WEB}/epreuves?affichage=grille&q=${encodeURIComponent("CENTRALE-SUPÉLEC Physique")}`);
    verifier("catalogue", "casse, accents et tirets ignorés : même nombre de résultats",
      (await cartes(page).count()) === metas.length, String(await cartes(page).count()));

    // Liste plate : chaque épreuve une seule fois, sans groupes ; pages disjointes.
    await page.goto(`${WEB}/epreuves?affichage=grille`);
    const page1 = await slugsDe(page);
    verifier("catalogue", "liste plate sans doublon de slug ni groupe par famille",
      page1.length > 0 && new Set(page1).size === page1.length && (await page.locator(".catalogue__groupe, .catalogue__table").count()) === 0,
      `${page1.length} cartes`);
    const annees = await anneesDe(page);
    verifier("catalogue", "tri par défaut : sessions décroissantes", annees.every((a, i) => !i || annees[i - 1] >= a), annees.slice(0, 5).join(" "));
    const pages = page.getByRole("navigation", { name: "Pages du catalogue" });
    await Promise.all([page.waitForURL(/page=2/), pages.getByRole("link", { name: "Page 2", exact: true }).click()]);
    const page2 = await slugsDe(page);
    verifier("catalogue", "pagination numérotée : page 2 courante, aucune fiche de la page 1",
      (await pages.locator('[aria-current="page"]').innerText()) === "2" && page2.length > 0 && page2.every((s) => !page1.includes(s)));
    await page.goto(`${WEB}/epreuves?sort=anciennes&affichage=grille`);
    const anciennes = await anneesDe(page);
    verifier("catalogue", "sans JS, ?sort=anciennes : sessions croissantes", anciennes.length > 0 && anciennes.every((a, i) => !i || anciennes[i - 1] <= a), anciennes.slice(0, 5).join(" "));
    await Promise.all([
      page.waitForURL((url) => url.searchParams.get("sort") === "concours"),
      (async () => {
        await page.locator(".tri-catalogue > summary").click();
        await page.getByRole("list", { name: "Trier par" }).getByRole("link", { name: "Concours (A → Z)" }).click();
      })(),
    ]);
    verifier("catalogue", "sans JS, la puce Tri (<details> de liens) mène à ?sort=concours", true, page.url());

    // Ordre d'une page d'annonces et titre qui décrit la recherche.
    const titreH1 = async (chemin) => {
      await page.goto(`${WEB}${chemin}`);
      return (await page.getByRole("heading", { level: 1 }).innerText()).trim();
    };
    const titresAttendus = [
      ["/epreuves", "Annales : tous les concours"],
      ["/epreuves?famille=ingenieurs", "Annales Ingénieurs : toutes les sessions"],
      ["/epreuves?famille=ingenieurs&concours=CCINP&annee=2025", "Annales CCINP : session 2025"],
    ];
    for (const [chemin, attendu] of titresAttendus) {
      const lu = await titreH1(chemin);
      verifier("catalogue", `titre descriptif ${chemin} → « ${attendu} »`, lu === attendu, lu);
    }
    await page.goto(`${WEB}/epreuves?affichage=grille`);
    const ordre = await page.evaluate(() => {
      const y = (sel) => document.querySelector(sel)?.getBoundingClientRect().top ?? NaN;
      return [y(".tri-catalogue"), y("main h1"), y(".resultats-catalogue__nombre"), y(".cartes-epreuves")];
    });
    verifier("catalogue", "ordre : puces, titre h1, « N épreuves », cartes ; plus de « Annales corrigées » en titre",
      ordre.every((v, i) => !i || ordre[i - 1] < v) && !(await page.getByRole("heading", { name: "Annales corrigées" }).count()) &&
      /^[\d\s\u202f]+ épreuves?$/.test(await page.locator(".resultats-catalogue__nombre").innerText()), ordre.join(" < "));
    const textesCartes = await cartes(page).allInnerTexts();
    verifier("catalogue", "aucune carte ne contient « Sujet et rapport », « Corrigé disponible » ni « Nouveau »",
      textesCartes.length > 0 && textesCartes.every((t) => !/Sujet et rapport|Corrigé disponible|Nouveau/.test(t)), `${textesCartes.length} cartes`);
    await page.goto(`${WEB}/epreuves?famille=ingenieurs&concours=CCINP&affichage=grille`);
    verifier("catalogue", "liste filtrée sur un concours : pas de logo de banque dans les cartes",
      (await cartes(page).count()) > 0 && (await page.locator(".cartes-epreuves .carte-epreuve__banque, .cartes-epreuves .logo-banque").count()) === 0,
      `${await cartes(page).count()} cartes`);
    await ctx.close();

    // Avec JavaScript : tri par le menu, et jamais d'appel du navigateur à la liste de l'API.
    const appels = [];
    const avecJs = await navigateur.newPage();
    avecJs.on("request", (r) => appels.push(new URL(r.url()).pathname));
    await avecJs.goto(`${WEB}/epreuves?q=maths&affichage=grille`, { waitUntil: "networkidle" });
    const bandeauJs = avecJs.getByRole("search", { name: "Rechercher une épreuve" }).locator('input[name="q"]').first();
    verifier("catalogue", "le champ du bandeau est prérempli avec la recherche", (await bandeauJs.inputValue()) === "maths");
    await Promise.all([
      avecJs.waitForURL((url) => url.searchParams.get("sort") === "concours" && url.searchParams.get("q") === "maths"),
      (async () => {
        await avecJs.locator(".tri-catalogue > summary").filter({ hasText: "Tri : Plus récentes" }).click();
        await avecJs.getByRole("list", { name: "Trier par" }).getByRole("link", { name: "Concours (A → Z)" }).click();
      })(),
    ]);
    await cartes(avecJs).first().waitFor();
    verifier("catalogue", "puce « Tri : Plus récentes » → Concours (A → Z) : ?sort=concours, recherche conservée, menu refermé",
      (await avecJs.locator(".tri-catalogue > summary").innerText()).includes("Tri : Concours") &&
      !(await avecJs.locator(".tri-catalogue").evaluate((d) => d.open)), avecJs.url());
    const affichages = await avecJs.getByRole("navigation", { name: "Affichage des résultats" }).getByRole("link").allInnerTexts();
    verifier("catalogue", "plus de « Trier par » en select ; bascule Sessions | Grille | Liste visible dans la page",
      (await avecJs.locator("main select").count()) === 0 && affichages.join("|") === "Sessions|Grille|Liste", affichages.join(" | "));
    // Un clic hors du menu de tri le referme.
    await avecJs.locator(".tri-catalogue > summary").click();
    const triOuvert = await avecJs.locator(".tri-catalogue").evaluate((d) => d.open);
    await avecJs.locator(".resultats-catalogue__titre").click();
    verifier("catalogue", "un clic hors du menu de tri le referme",
      triOuvert && !(await avecJs.locator(".tri-catalogue").evaluate((d) => d.open)));
    // Vue Liste : une épreuve par ligne, sans aperçu du sujet.
    await Promise.all([
      avecJs.waitForURL((url) => url.searchParams.get("affichage") === "liste"),
      avecJs.getByRole("navigation", { name: "Affichage des résultats" }).getByRole("link", { name: "Liste", exact: true }).click(),
    ]);
    const liste = avecJs.locator(".cartes-epreuves--liste");
    await liste.waitFor();
    const vueListe = await liste.evaluate((ul) => ({
      colonnes: getComputedStyle(ul).gridTemplateColumns.split(" ").length,
      apercus: ul.querySelectorAll(".carte-epreuve__apercu").length,
      cartes: ul.querySelectorAll("a.carte-epreuve").length,
      hauteur: Math.round(ul.querySelector("a.carte-epreuve")?.getBoundingClientRect().height ?? 0),
    }));
    verifier("catalogue", "vue Liste (?affichage=liste) : une colonne de lignes compactes, sans aperçu, recherche conservée",
      vueListe.colonnes === 1 && vueListe.apercus === 0 && vueListe.cartes > 0 && vueListe.hauteur < 120 &&
      new URL(avecJs.url()).searchParams.get("q") === "maths", JSON.stringify(vueListe));
    await avecJs.screenshot({ path: join(preuves, "catalogue-vue-liste.png") });
    await avecJs.screenshot({ path: join(preuves, "catalogue-avec-js.png"), fullPage: true });

    // La page défile dans le document : le retour arrière retrouve la position.
    const retour = await navigateur.newPage({ viewport: { width: 1280, height: 700 } });
    retour.on("request", (r) => appels.push(new URL(r.url()).pathname));
    await retour.goto(`${WEB}/epreuves?affichage=grille`, { waitUntil: "networkidle" });
    // Au bureau, les cartes remplissent la largeur en grille : plusieurs par rangée, sans vide à droite.
    // On mesure les cartes elles-mêmes : la liste (<ul> en grille) fait toujours toute la largeur.
    const grille = await retour.evaluate(() => {
      const resultats = document.querySelector(".resultats-catalogue").getBoundingClientRect();
      const cartes = [...document.querySelectorAll(".cartes-epreuves > li")].map((li) => li.getBoundingClientRect());
      const rangee = cartes.filter((r) => Math.round(r.top) === Math.round(cartes[0].top));
      return {
        parRangee: rangee.length,
        gauche: Math.round(rangee[0].left - resultats.left),
        droite: Math.round(resultats.right - Math.max(...rangee.map((r) => r.right))),
      };
    });
    verifier("catalogue", "bureau (1280 px) : au moins trois cartes par rangée, qui vont d'un bord à l'autre des résultats",
      grille.parRangee >= 3 && Math.abs(grille.gauche) <= 1 && Math.abs(grille.droite) <= 1,
      `${grille.parRangee} par rangée, vide à gauche ${grille.gauche} px, à droite ${grille.droite} px`);
    // La grille ne vise que la liste du catalogue : les carrousels (accueil, similaires) défilent toujours.
    for (const chemin of ["/", `/epreuves/${SLUG}`]) {
      await retour.goto(`${WEB}${chemin}`, { waitUntil: "networkidle" });
      const listes = await retour.evaluate(() => [...document.querySelectorAll(".cartes-epreuves")].map((ul) => ({
        carrousel: ul.classList.contains("cartes-epreuves--carrousel"),
        flux: getComputedStyle(ul).gridAutoFlow,
        defile: getComputedStyle(ul).overflowX,
      })));
      verifier("catalogue", `${chemin} : listes de cartes en carrousel défilant, aucune en grille`,
        listes.length > 0 && listes.every((l) => l.carrousel && l.flux.includes("column") && l.defile === "auto"), JSON.stringify(listes));
    }
    await retour.goto(`${WEB}/epreuves?affichage=grille`, { waitUntil: "networkidle" });
    const categories = await retour.evaluate(() => {
      const ul = document.querySelector(".entete__categories ul");
      return { liens: ul.querySelectorAll("a").length, tient: ul.scrollWidth <= ul.clientWidth, hauteur: ul.getBoundingClientRect().height };
    });
    verifier("catalogue", "bureau : ligne des catégories sous le bandeau, sur une seule ligne",
      categories.liens > 1 && categories.tient && categories.hauteur < 60, JSON.stringify(categories));
    const hauteur = await retour.evaluate(() => document.documentElement.scrollHeight - window.innerHeight);
    const cibleDefilement = Math.min(1500, hauteur);
    await retour.evaluate((y) => window.scrollTo(0, y), cibleDefilement);
    await retour.waitForFunction((y) => Math.abs(window.scrollY - y) < 2, cibleDefilement);
    // Bureau : la ligne marque · recherche · Faire un don · liens reste collée en haut ; les
    // catégories et les puces sont parties avec la page.
    const bureau = await retour.evaluate(() => {
      const r = (sel) => document.querySelector(sel).getBoundingClientRect().toJSON();
      return {
        entete: r(".entete"), marque: r(".entete__marque"), champ: r(".entete__recherche-champ"),
        cta: r(".entete__cta"), categories: r(".entete__categories").bottom,
        puces: Math.max(...[...document.querySelectorAll(".puces")].map((p) => p.getBoundingClientRect().bottom)),
      };
    });
    const surLaLigne = (b) => b.top >= bureau.entete.top && b.bottom <= bureau.entete.bottom;
    verifier("catalogue", "au défilement (bureau) : marque, recherche puis Faire un don collés en haut sur une ligne, catégories et puces parties",
      bureau.entete.top === 0 && surLaLigne(bureau.marque) && surLaLigne(bureau.champ) && surLaLigne(bureau.cta) &&
      bureau.marque.right <= bureau.champ.left && bureau.champ.right <= bureau.cta.left &&
      bureau.categories <= 0 && bureau.puces <= 0,
      `en-tête ${bureau.entete.top}–${bureau.entete.bottom}, catégories ${bureau.categories}, puces ${bureau.puces}`);
    const fiche = await retour.evaluateHandle(() =>
      [...document.querySelectorAll(".cartes-epreuves a.carte-epreuve")].find((a) => {
        const r = a.getBoundingClientRect();
        return r.width > 0 && r.top > 80 && r.bottom < window.innerHeight - 20;
      }));
    const avant = await retour.evaluate(() => window.scrollY);
    await Promise.all([retour.waitForURL(/\/epreuves\/[^/?]+/), fiche.click()]);
    await retour.goBack();
    await retour.waitForURL((url) => url.pathname === "/epreuves");
    await retour.waitForFunction((y) => Math.abs(window.scrollY - y) < 50, avant, { timeout: 5000 }).catch(() => {});
    const apres = await retour.evaluate(() => window.scrollY);
    verifier("catalogue", "retour arrière : la position de défilement est restaurée",
      avant > 500 && Math.abs(apres - avant) < 50, `avant ${avant} px, après ${apres} px (page de ${hauteur} px)`);
    await retour.close();

    const tel = await navigateur.newContext({ viewport: { width: 320, height: 750 }, colorScheme: "dark" });
    const mobile = await tel.newPage();
    mobile.on("request", (r) => appels.push(new URL(r.url()).pathname));
    await mobile.goto(`${WEB}/epreuves?annee=2026&affichage=grille`, { waitUntil: "networkidle" });
    await mobile.screenshot({ path: join(preuves, "catalogue-liste-mobile.png") });
    const suivant = mobile.getByRole("link", { name: "Page suivante" });
    // Sessions | Grille | Liste se règle aussi dans le panneau des filtres (réglage « Affichage »).
    const choisirAffichage = async (libelle) => {
      await mobile.getByRole("button", { name: /^Filtres/ }).click();
      const dialogue = mobile.getByRole("dialog");
      const groupe = dialogue.getByRole("group", { name: "Affichage" });
      await groupe.locator("label", { hasText: libelle }).click();
      if (!(await groupe.getByRole("radio", { name: libelle }).isChecked())) throw new Error(`Affichage ${libelle} non coché`);
      await dialogue.getByRole("button", { name: /^Afficher/ }).click();
    };
    await choisirAffichage("Sessions");
    const vueSessions = mobile.locator(".tuiles-sessions");
    await vueSessions.waitFor();
    verifier("catalogue", "mobile : vue Sessions sur une colonne, sans défilement horizontal", await vueSessions.evaluate((el) =>
      getComputedStyle(el).gridTemplateColumns.split(" ").length === 1 &&
      document.documentElement.scrollWidth <= window.innerWidth,
    ));
    await mobile.screenshot({ path: join(preuves, "catalogue-sessions-mobile.png") });
    await suivant.click();
    await mobile.waitForURL((url) => url.searchParams.get("page") === "2");
    verifier("catalogue", "pagination des tuiles : l’année et la vue Sessions restent actives", new URL(mobile.url()).searchParams.get("annee") === "2026" && !new URL(mobile.url()).searchParams.has("affichage"));
    await choisirAffichage("Grille");
    await mobile.waitForURL((url) => url.searchParams.get("affichage") === "grille");
    verifier("catalogue", "Affichage : Grille (panneau) : l’année est conservée", new URL(mobile.url()).searchParams.get("annee") === "2026");

    // Panneau Filtres : brouillon, compte en direct (route /epreuves/compte), puis application.
    await mobile.goto(`${WEB}/epreuves?famille=ingenieurs&q=demo`, { waitUntil: "networkidle" });
    const mathsDemo = vueSessions.getByRole("link", { name: "Maths A, Corrigé IA disponible", exact: true });
    const physiqueDemo = vueSessions.getByRole("link", { name: "Physique", exact: true });
    const legendeCoches = mobile.getByRole("list", { name: "Signification des coches" });
    verifier("catalogue", "vue Sessions : coche accessible pour le corrigé, légende des deux symboles",
      await mathsDemo.isVisible() && (await mathsDemo.locator('.coche-corrige[title="Corrigé IA disponible"]').allTextContents()).join("") === "✓" &&
      await physiqueDemo.isVisible() && (await physiqueDemo.locator(".coche-corrige").count()) === 0 &&
      await legendeCoches.getByText("✓✓ Corrigé relu par une autre IA", { exact: true }).isVisible());
    verifier("catalogue", "vue Sessions : les icônes décoratives distinguent les maths et la physique",
      (await mathsDemo.locator('.puce-epreuve__icone[aria-hidden="true"]').allTextContents()).join("") === "π" &&
      (await physiqueDemo.locator('.puce-epreuve__icone[aria-hidden="true"]').allTextContents()).join("") === "🔭");
    await mobile.screenshot({ path: join(preuves, "catalogue-coches-mobile.png") });
    const rapides = mobile.getByRole("group", { name: "Filtres rapides" });
    const boutons = await rapides.getByRole("button").evaluateAll((b) => b.map((e) => e.getAttribute("aria-label") ?? e.textContent));
    const pastille = await rapides.locator(".puce--ronde .puce__compte").innerText();
    const actives = mobile.getByRole("group", { name: "Autres filtres, tri et affichage" });
    verifier("catalogue", "rangée 1 : la catégorie choisie dans son bouton (Ingénieurs ×), Concours…Documents, bouton rond Filtres (pastille 1) ; rangée 2 : Recherche ×, Tri",
      boutons.join("|") === "Catégorie : Ingénieurs, modifier|Concours|Filière|Matière|Session|Documents|Filtres, 1 actif" && pastille === "1" &&
      (await rapides.locator(".puce-choix").innerText()).includes("Ingénieurs") &&
      (await rapides.getByRole("link", { name: "Retirer le filtre Catégorie" }).count()) === 1 &&
      (await actives.getByRole("link", { name: /^Retirer le filtre Ingénieurs/ }).count()) === 0 &&
      (await actives.getByRole("link", { name: "Retirer le filtre Recherche : demo" }).count()) === 1 &&
      (await actives.locator(".tri-catalogue > summary").innerText()).includes("Tri : Plus récentes"), `${boutons.join(" | ")} / ${pastille}`);
    await rapides.getByRole("button", { name: "Session", exact: true }).click();
    const panneau = mobile.getByRole("dialog");
    const choix = panneau.locator(".panneau-filtres__option > span:first-child");
    const sessions = await choix.allTextContents();
    await mobile.screenshot({ path: join(preuves, "catalogue-choix-sessions-mobile.png") });
    await panneau.getByRole("checkbox", { name: "2024", exact: true }).check();
    verifier("catalogue", "les sessions restent décroissantes après avoir coché une année",
      sessions.length > 1 && sessions.every((annee, i) => !i || Number(sessions[i - 1]) > Number(annee)) &&
      JSON.stringify(await choix.allTextContents()) === JSON.stringify(sessions), sessions.join(" "));
    verifier("catalogue", "la session cochée reste en brouillon", !new URL(mobile.url()).searchParams.has("annee"));
    await panneau.getByRole("button", { name: "Valider la sélection" }).click();
    await panneau.getByRole("button", { name: "Afficher 1 épreuve", exact: true }).click();
    await mobile.waitForURL((url) => url.searchParams.get("annee") === "2024");
    const retirerSession = rapides.getByRole("link", { name: "Retirer le filtre Session" });
    await retirerSession.waitFor();
    verifier("catalogue", "la session choisie s’affiche dans son bouton",
      (await rapides.getByRole("button", { name: "Session : 2024, modifier" }).innerText()).trim() === "2024");
    await mobile.screenshot({ path: join(preuves, "catalogue-filtres-mobile.png") });
    await retirerSession.click();
    await mobile.waitForURL((url) => !url.searchParams.has("annee"));
    verifier("catalogue", "poser et retirer un filtre conserve la vue Sessions", !new URL(mobile.url()).searchParams.has("affichage") && await vueSessions.getByRole("link", { name: /Maths A/ }).count() > 0);

    await rapides.getByRole("button", { name: "Matière", exact: true }).click();
    const matieres = await choix.allTextContents();
    // La puce Matière propose des grandes matières (disciplines), pas les intitulés d'épreuve.
    verifier("catalogue", "la puce Matière ouvre les grandes matières (Mathématiques, sans « Maths A »), « Autres » en dernier",
      (await panneau.getByRole("heading", { name: "Matière", exact: true }).count()) > 0 &&
      matieres.includes("Mathématiques") && !matieres.includes("Maths A") &&
      (!matieres.includes("Autres épreuves") || matieres.at(-1) === "Autres épreuves"), matieres.join(" | "));
    await mobile.keyboard.press("Escape");
    await panneau.waitFor({ state: "hidden" });

    // Un clic sur le voile, hors du panneau, le ferme (au bureau : au téléphone il occupe l'écran).
    const pageBureau = await navigateur.newPage({ viewport: { width: 1280, height: 900 } });
    await pageBureau.goto(`${WEB}/epreuves?famille=ingenieurs`, { waitUntil: "networkidle" });
    await pageBureau.getByRole("group", { name: "Filtres rapides" }).getByRole("button", { name: "Concours", exact: true }).click();
    const dialogueBureau = pageBureau.getByRole("dialog");
    await dialogueBureau.waitFor();
    await pageBureau.mouse.click(20, 450);
    await dialogueBureau.waitFor({ state: "hidden", timeout: 3000 }).catch(() => {});
    verifier("catalogue", "un clic hors du panneau des filtres le ferme, sans rien appliquer",
      !(await dialogueBureau.isVisible()) && new URL(pageBureau.url()).searchParams.get("famille") === "ingenieurs");
    await pageBureau.close();

    await rapides.getByRole("button", { name: "Documents", exact: true }).click();
    verifier("catalogue", "documents en ordre alphabétique",
      (await choix.allTextContents()).join("|") === "Avec corrigé|Avec rapport du jury|Avec sujet");
    await panneau.getByRole("checkbox", { name: "Avec corrigé", exact: true }).check();
    await panneau.getByRole("checkbox", { name: "Corrigé guidé", exact: true }).check();
    await mobile.keyboard.press("Escape");
    await panneau.waitFor({ state: "hidden" });
    verifier("catalogue", "Échap annule le choix de documents", !new URL(mobile.url()).searchParams.has("corrige"));
    await rapides.getByRole("button", { name: "Documents", exact: true }).click();
    await panneau.getByRole("checkbox", { name: "Avec corrigé", exact: true }).check();
    await panneau.getByRole("checkbox", { name: "Corrigé guidé", exact: true }).check();
    await panneau.getByRole("button", { name: "Valider la sélection" }).click();
    await panneau.getByRole("button", { name: "Afficher 1 épreuve", exact: true }).click();
    await mobile.waitForURL((url) => url.searchParams.get("format_corrige") === "guide");
    await rapides.getByRole("link", { name: "Retirer le filtre Documents", exact: true }).waitFor();
    verifier("catalogue", "le format guidé s’applique et s’affiche dans le bouton Documents",
      await vueSessions.getByRole("link", { name: /Maths A/ }).count() > 0 &&
      (await rapides.getByRole("button", { name: /^Documents : / }).innerText()).includes("Corrigé guidé"));
    await rapides.getByRole("button", { name: /^Filtres/ }).click();
    await panneau.getByRole("button", { name: "Effacer", exact: true }).click();
    await panneau.getByRole("button", { name: /^Afficher \d/ }).click();
    await mobile.waitForURL((url) => !url.searchParams.has("famille") && !url.searchParams.has("format_corrige"));
    verifier("catalogue", "Effacer conserve le texte et la vue Sessions", new URL(mobile.url()).searchParams.get("q") === "demo" && !new URL(mobile.url()).searchParams.has("affichage"));
    // Épreuves : la page n'envoie que celles choisies (`menusPage`) ; le panneau charge la liste à l'ouverture.
    const pageCatalogue = await (await fetch(`${WEB}/epreuves`)).text();
    // L'état de la page porte aussi `"matiere":[]` : on cherche la liste d'options du menu.
    const sansListe = !pageCatalogue.includes('\\"matiere\\":[{\\"valeur\\"');
    await rapides.getByRole("button", { name: /^Filtres/ }).click();
    await panneau.getByRole("button", { name: /^Épreuve/ }).click();
    await panneau.locator(".panneau-filtres__option").first().waitFor();
    const epreuves = await panneau.locator(".panneau-filtres__option").count();
    verifier("catalogue", "la page n'envoie pas la liste des épreuves ; le panneau la charge à l'ouverture",
      sansListe && epreuves > 1, `${epreuves} épreuve(s) dans le panneau, liste absente de la page : ${sansListe}`);
    await panneau.getByRole("button", { name: "Fermer les filtres" }).click();
    await tel.close();
    await avecJs.close();

    const api = appels.filter((chemin) => /^\/api\/catalog\/(epreuves|accueil|instantane)/.test(chemin));
    verifier("catalogue", "aucun appel du navigateur à /api/catalog/epreuves* (ni instantané)", api.length === 0, api.slice(0, 3).join(" "));
    verifier("catalogue", "le compte du panneau passe par la route Next /epreuves/compte", appels.includes("/epreuves/compte"));
  },

  // Catégories et facettes dépendantes.
  async familles(navigateur) {
    // La démo n'a pas de banque de commerce : une fiche BCE 2025 temporaire, dans la base
    // de cette instance seulement (effacée par nettoyer.sh). Sans URL : rien n'est inventé.
    semer(FICHE_COMMERCE_PY);
    // L'instantané est mis en cache 60 s par Next : attendre que la fiche semée apparaisse.
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const page = await ctx.newPage();
    const semee = page.locator(`a[href="/epreuves/${SLUG_COMMERCE}"]`);
    for (let essai = 0; essai < 20; essai += 1) {
      await page.goto(`${WEB}/epreuves?famille=commerce&q=verification`);
      if (await semee.count()) break;
      await page.waitForTimeout(5000);
    }
    verifier("familles", "la fiche BCE 2025 est trouvée sous Commerce sans régler l'année", (await semee.count()) > 0);
    await page.goto(`${WEB}/epreuves`);
    const nav = page.getByRole("navigation", { name: "Famille de concours" });
    const commerce = nav.getByRole("link", { name: "Commerce" });
    verifier("familles", "les onze familles et Tous les concours sont proposés", (await nav.getByRole("link").count()) === 12 && (await commerce.count()) === 1, await nav.innerText());
    verifier("familles", "Enseignement, qui a des épreuves (registre), est proposé", (await nav.getByRole("link", { name: "Enseignement" }).count()) === 1);
    await Promise.all([page.waitForURL(/famille=commerce/), commerce.click()]);
    verifier("familles", "sans JS, Commerce → ?famille=commerce, sans année", /\/epreuves\?famille=commerce$/.test(page.url()), page.url());
    const xens = await page.locator('a[href^="/epreuves/x-ens_"]').count();
    verifier("familles", "aucune fiche X-ENS sous Commerce", xens === 0, `${xens} lien(s)`);
    const courant = await nav.locator('[aria-current="page"]').innerText();
    verifier("familles", "Commerce marqué comme page courante", courant === "Commerce", courant);
    await page.screenshot({ path: join(preuves, "familles-commerce-sans-js.png"), fullPage: true });
    await ctx.close();

    const avecJs = await navigateur.newPage({ viewport: { width: 375, height: 800 } });
    await avecJs.goto(`${WEB}/epreuves?famille=ingenieurs&filiere=MP&annee=2026`, { waitUntil: "networkidle" });
    await avecJs.getByRole("group", { name: "Filtres rapides" }).getByRole("button", { name: "Catégorie : Ingénieurs, modifier", exact: true }).click();
    const dialogue = avecJs.getByRole("dialog");
    const [reinitialiser, ...categories] = await dialogue.locator(".panneau-filtres__option > span:first-child").allTextContents();
    const comparer = new Intl.Collator("fr", { sensitivity: "base" }).compare;
    verifier("familles", "catégories en ordre alphabétique après Toutes les catégories, avec leurs effectifs",
      reinitialiser === "Toutes les catégories" && categories.length > 1 &&
      categories.every((nom, i) => !i || comparer(categories[i - 1], nom) <= 0) &&
      (await dialogue.locator(".panneau-filtres__nombre").count()) === categories.length);
    await dialogue.getByRole("radio", { name: "Enseignement", exact: true }).check();
    await dialogue.getByRole("button", { name: "Valider la sélection" }).click();
    await dialogue.getByRole("button", { name: /^Discipline/ }).click();
    await dialogue.getByRole("checkbox", { name: "Maths", exact: true }).waitFor();
    verifier("familles", "Enseignement propose ses disciplines, sans MP", await dialogue.getByRole("checkbox", { name: "MP", exact: true }).count() === 0);
    await avecJs.screenshot({ path: join(preuves, "familles-disciplines.png") });
    await dialogue.getByRole("button", { name: "Valider la sélection" }).click();
    await dialogue.getByRole("button", { name: /^Afficher \d/ }).click();
    await avecJs.waitForURL(/famille=enseignement/);
    const filtre = new URL(avecJs.url()).searchParams;
    verifier("familles", "changer de catégorie retire MP et conserve 2026", !filtre.has("filiere") && filtre.get("annee") === "2026");

    await avecJs.goto(`${WEB}/epreuves?q=demo`);
    verifier("familles", "toutes les sessions par défaut incluent la démo 2024",
      await avecJs.locator('a[href="/epreuves/demo_mp_maths-a_2024"]').count() > 0);
    await avecJs.close();
  },

  // Fiche-annonce : fil d'Ariane, critères, documents en liens, Brut | Guidé, actions, similaires.
  async fiche(navigateur) {
    // On ne retire que ce qu'on a posé : le fichier, puis les dossiers créés pour lui.
    const metaPosee = !existsSync(META_DEMO);
    const copiePosee = !existsSync(FICHIER_COPIE);
    // Dossiers créés pour ces fichiers, du plus profond au plus haut (`data` existe déjà).
    const parents = (fichier) => {
      const liste = [];
      for (let d = join(fichier, ".."); d !== join(racine, "data"); d = join(d, "..")) liste.push(d);
      return liste;
    };
    const crees = [...parents(META_DEMO), ...parents(FICHIER_COPIE)].filter((d) => !existsSync(d));
    if (metaPosee) {
      mkdirSync(join(META_DEMO, ".."), { recursive: true });
      writeFileSync(META_DEMO, JSON.stringify({ historique: { dossier: DOSSIER_DEMO, date: "2026-11-21", modele: null } }));
    }
    if (copiePosee) {
      mkdirSync(join(FICHIER_COPIE, ".."), { recursive: true });
      writeFileSync(FICHIER_COPIE, "## Question 1\n\nRéponse de la copie de vérification.\n");
    }
    semer(FICHE_COPIE_PY);
    try {
      await parcoursFiche(navigateur);
    } finally {
      if (metaPosee) rmSync(META_DEMO, { force: true });
      if (copiePosee) rmSync(FICHIER_COPIE, { force: true });
      for (const dossier of crees) rmSync(dossier, { recursive: true, force: true });
    }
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
      ["/compte", "/contribuer"],
      ["/compte/connexion", "/contribuer"],
      ["/compte/depots/1", "/contribuer"],
      ["/abonnement/annuel", "/soutenir"],
      // Fiches HEC 2025 renommées en BCE (SLUGS_RENOMMES), sous-chemins compris.
      ["/epreuves/hec_ecg_esh_2025", "/epreuves/bce_ecg_esh-essec-hec_2025"],
      // Slash final retiré par le proxy (hors /api).
      ["/methode/", "/methode"],
      ["/?q=maths&annee=2024", "/epreuves?q=maths&annee=2024"],
      ["/?concours=X-ENS", "/epreuves?concours=X-ENS"],
    ]) {
      const r = await ctx.request.get(`${WEB}${depart}`, { maxRedirects: 0 });
      const lieu = new URL(r.headers().location ?? "", WEB);
      const cible = `${lieu.pathname}${lieu.search}`;
      verifier("redirections", `${depart} → ${arrivee} en 308`, r.status() === 308 && cible === arrivee, `${r.status()} ${cible}`);
    }
    const accueil = await ctx.request.get(`${WEB}/?utm_source=x`, { maxRedirects: 0 });
    verifier("redirections", "un accueil sans filtre reste sur place", accueil.status() === 200, String(accueil.status()));
    // Plan du site : convention Next (`app/sitemap.ts`), une seule adresse, pages fixes et fiches.
    const plan = await ctx.request.get(`${WEB}/sitemap.xml`);
    const xml = await plan.text();
    verifier("redirections", "/sitemap.xml : urlset avec l'accueil et des fiches",
      plan.status() === 200 && /<urlset/.test(xml) && /<loc>https:\/\/[^<]+\/epreuves\/[^<]+<\/loc>/.test(xml) && !/sitemapindex/.test(xml),
      `${plan.status()} ${(xml.match(/<loc>/g) ?? []).length} adresses`);
    const robots = await (await ctx.request.get(`${WEB}/robots.txt`)).text();
    verifier("redirections", "robots.txt annonce /sitemap.xml", /Sitemap: https:\/\/[^\s]+\/sitemap\.xml/.test(robots));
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
    verifier("telephone", "tableau des modèles rendu en <table> au téléphone", (await page.locator(".copie-prose table").count()) > 0);
    await page.screenshot({ path: join(preuves, "telephone-corrige.png"), fullPage: true });
    // Un sommaire sticky ne doit pas recouvrir le menu Formats déplié : le point central
    // du lien doit appartenir au lien lui-même (sinon un autre élément intercepte le clic).
    const auDessus = (lien) => lien.evaluate((el) => {
      const r = el.getBoundingClientRect();
      const dessus = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return el === dessus || el.contains(dessus);
    });
    const vues = page.getByRole("group", { name: "Vue du document", exact: true });
    await page.getByText("Formats", { exact: false, selector: "summary" }).click();
    const markdown = vues.getByRole("link", { name: "Markdown", exact: true });
    verifier("telephone", "menu Formats : Markdown au-dessus du sommaire (rien ne le recouvre)", await auDessus(markdown));
    await markdown.click();
    await page.waitForURL((url) => url.searchParams.get("vue") === "source");
    await page.locator("#corps-markdown pre").waitFor();
    if (!(await vues.getByRole("link", { name: "Lecture", exact: true }).isVisible())) {
      await page.getByText("Formats", { exact: false, selector: "summary" }).click();
    }
    const lecture = vues.getByRole("link", { name: "Lecture", exact: true });
    verifier("telephone", "menu Formats : Lecture au-dessus du sommaire (rien ne le recouvre)", await auDessus(lecture));
    await lecture.click();
    await page.waitForURL((url) => url.searchParams.get("vue") !== "source");
    await page.locator(".katex").first().waitFor({ timeout: 15000 });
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
    verifier("accueil", "les concours sont dépliés à l’arrivée", await tuiles.first().isVisible());
    // Ordre des rubriques : Récemment ajoutées (#529), Par concours, Épreuves récentes, puis Catégories en dernier.
    const rubriques = await page.locator(".accueil > section.accueil__bloc h2").allInnerTexts();
    verifier("accueil", "rubriques : Récemment ajoutées, Par concours, Épreuves récentes, Catégories",
      rubriques.join(" | ") === "Récemment ajoutées | Par concours | Épreuves récentes | Catégories", rubriques.join(" | "));
    const rangees = await page.locator("#concours .tuiles__liste").evaluateAll((uls) => uls.map((ul) => ({
      flux: getComputedStyle(ul).gridAutoFlow, aimant: getComputedStyle(ul).scrollSnapType, defile: getComputedStyle(ul).overflowX,
    })));
    verifier("accueil", "une rangée défilante aimantée par famille, comme les catégories",
      rangees.length > 0 && rangees.every((r) => r.flux.startsWith("column") && r.aimant.startsWith("x") && r.defile === "auto"),
      JSON.stringify(rangees[0]));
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
    const categories = await page.locator("a.categorie").evaluateAll((a) => a.map((l) => [l.dataset.famille, l.getAttribute("href"), l.textContent]));
    verifier("accueil", "catégories avec effectifs → /epreuves?famille=…",
      categories.length > 0 && categories.every(([id, href, texte]) => href === `/epreuves?famille=${id}` && /\d épreuve/.test(texte)),
      categories.map((c) => c[0]).join(" "));
    const listeRecentes = page.getByRole("list", { name: "Épreuves récentes" });
    const recentes = await listeRecentes.locator("a.carte-epreuve").count();
    verifier("accueil", "épreuves récentes en cartes", recentes > 0, `${recentes} cartes`);
    const carrousel = await listeRecentes.evaluate((ul) => ({
      flux: getComputedStyle(ul).gridAutoFlow, aimant: getComputedStyle(ul).scrollSnapType, deborde: ul.scrollWidth > ul.clientWidth,
    }));
    verifier("accueil", "épreuves récentes en carrousel horizontal aimanté (CSS)",
      carrousel.flux.startsWith("column") && carrousel.aimant.startsWith("x") && carrousel.deborde, JSON.stringify(carrousel));
    const carte = listeRecentes.locator("a.carte-epreuve").first();
    // Titre et méta sont regroupés dans `carte-epreuve__identite` (encadré « Consulter le sujet » s'il y a lieu).
    const lignes = await carte.evaluate((a) => [...a.children].flatMap((e) =>
      e.classList.contains("carte-epreuve__identite") ? [...e.children] : [e]).map((e) => e.className.split(" ")[0])
      .filter((c) => c !== "carte-epreuve__ouvrir-sujet" && c !== "carte-epreuve__apercu"));
    const sansBadge = lignes[0] === "carte-epreuve__badge" ? lignes.slice(1) : lignes;
    verifier("accueil", "carte façon offre : [badge], titre, filière · session (en gras), [note], logo + banque, sans vignette ni cœur",
      sansBadge[0] === "carte-epreuve__titre" && sansBadge[1] === "carte-epreuve__meta" &&
      (await carte.locator(".carte-epreuve__meta strong").count()) === 1 &&
      lignes.at(-1) === "carte-epreuve__banque" && (await carte.locator(".carte-epreuve__vignette").count()) === 0 &&
      (await carte.locator(".logo-banque").count()) === 1, lignes.join(" | "));
    const titreFiches = await page.locator("#recentes").innerText();
    verifier("accueil", "section « Épreuves récentes », plus de « Les plus vus »", titreFiches === "Épreuves récentes", titreFiches);
    // Tuiles classées par nombre d'épreuves dans chaque famille, sans compteur de vues.
    const groupes = await page.locator("#concours .tuiles").evaluateAll((blocs) =>
      blocs.map((bloc) => [...bloc.querySelectorAll(".tuile__detail")].map((d) => d.textContent ?? "")));
    const nombres = groupes.map((details) => details.map((d) => Number((/^([\d\s\u202f]+) épreuve/.exec(d)?.[1] ?? "0").replace(/\D/g, ""))));
    verifier("accueil", "tuiles classées par nombre d'épreuves, sans vues",
      nombres.every((liste) => liste.every((n, i) => !i || liste[i - 1] >= n)) && groupes.flat().every((d) => !/vue/.test(d)),
      JSON.stringify(groupes));
    const banniere = page.getByRole("banner");
    const don = banniere.getByRole("link", { name: "Faire un don", exact: true });
    verifier("accueil", "bandeau : bouton Faire un don → /soutenir, sans Connexion ni Soutenir",
      (await don.getAttribute("href")) === "/soutenir" && (await don.getAttribute("class"))?.includes("entete__cta") &&
      (await banniere.getByRole("link", { name: /Connexion|Compte|Soutenir/ }).count()) === 0);
    // « Soutenir » suit le lien de don de l'instance (VERIFY_LIEN_DON, absent par défaut).
    // Pied de page : une colonne par famille, intitulé → famille, puis ses concours.
    const colonnes = await page.locator("footer").getByRole("navigation", { name: "Concours par catégorie" }).locator("section")
      .evaluateAll((sections) => sections.map((s) => ({
        famille: s.querySelector("h2 a")?.getAttribute("href"),
        majuscules: getComputedStyle(s.querySelector("h2")).textTransform,
        concours: [...s.querySelectorAll("li a")].map((a) => a.getAttribute("href")),
      })));
    verifier("accueil", "pied : colonnes par famille en capitales, chaque concours → ?famille=…&concours=…",
      colonnes.length > 1 && colonnes.every((c) => /^\/epreuves\?famille=[\w-]+$/.test(c.famille) && c.majuscules === "uppercase" &&
        c.concours.length > 0 && c.concours.every((h) => h.startsWith(`${c.famille}&concours=`))),
      colonnes.map((c) => `${c.famille} (${c.concours.length})`).join(" "));
    const basDePage = await page.locator("footer").getByRole("navigation", { name: "Pied de page" }).getByRole("link").allInnerTexts();
    verifier("accueil", "pied : Contribuer, Méthode, Statistiques, Mentions légales, Confidentialité (+ Soutenir si don), sans thème",
      basDePage.join("|") === ["Contribuer", "Méthode", "Statistiques", "Mentions légales", "Confidentialité", ...(DON ? ["Soutenir"] : [])].join("|") &&
      (await page.locator("footer").getByRole("group", { name: "Thème d'affichage" }).count()) === 0, basDePage.join(" | "));
    verifier("accueil", DON ? "lien de don : Soutenir dans le pied de page" : "sans lien de don, pas de Soutenir dans le pied de page",
      (await page.locator("footer").getByRole("link", { name: "Soutenir" }).count()) === (DON ? 1 : 0) &&
      (await page.locator("footer").getByRole("link", { name: "Contribuer" }).count()) === 1);
    await page.screenshot({ path: join(preuves, "accueil-tuiles.png"), fullPage: true });
    const premiere = tuiles.first();
    const nom = await premiere.getAttribute("data-concours");
    await Promise.all([page.waitForURL(/\/epreuves\?/), premiere.click()]);
    const url = new URL(page.url());
    verifier("accueil", "clic tuile → /epreuves?famille=…&concours=…", url.searchParams.has("famille") && url.searchParams.has("concours"), page.url());
    const actif = page.getByRole("group", { name: "Filtres rapides" }).getByRole("button", { name: `Concours : ${nom}, modifier`, exact: true });
    await actif.waitFor({ timeout: 15000 });
    verifier("accueil", "la banque choisie s’affiche dans le bouton Concours, retirable",
      await actif.isVisible() && (await page.getByRole("group", { name: "Filtres rapides" }).getByRole("link", { name: "Retirer le filtre Concours" }).count()) === 1, `${nom}`);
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
    await sansJs.goto(`${WEB}/`);
    verifier("accueil", "sans JS, ☰ est un lien vers le catalogue",
      (await sansJs.getByRole("button", { name: "Ouvrir le menu" }).getAttribute("href")) === "/epreuves");
    const recherche = sansJs.getByRole("search", { name: "Rechercher une épreuve" });
    await recherche.getByRole("searchbox").fill("démo");
    await Promise.all([
      sansJs.waitForURL((url) => url.pathname === "/epreuves" && url.searchParams.get("q") === "démo"),
      recherche.getByRole("searchbox").press("Enter"),
    ]);
    verifier("accueil", "la recherche d’annales fonctionne sans JavaScript", true, sansJs.url());
    await sansJs.goto(`${WEB}/methode`);
    verifier("accueil", "la méthode reste accessible sur une page dédiée",
      await sansJs.getByRole("heading", { level: 1, name: "Comment un corrigé est rédigé" }).isVisible() &&
      await sansJs.locator(".specimen").isVisible());
    const soutenir = await sansJs.goto(`${WEB}/soutenir`);
    verifier("accueil", "/soutenir reste accessible par son adresse", soutenir?.status() === 200);
    const titrePartage = await sansJs.locator('meta[property="og:title"]').getAttribute("content");
    const marque = await sansJs.locator('meta[property="og:site_name"]').getAttribute("content");
    verifier("accueil", "/soutenir : titre de partage « Soutenir · <marque> »", Boolean(marque) && titrePartage === `Soutenir · ${marque}`, String(titrePartage));
    verifier("accueil", DON ? "/soutenir : Faire un don → le lien configuré" : "/soutenir sans lien de don : « Les dons ouvriront bientôt. »",
      DON
        ? (await sansJs.getByRole("link", { name: "Faire un don" }).getAttribute("href")) === DON
        : (await sansJs.getByText("Les dons ouvriront bientôt.").count()) === 1);
    await sansJs.goto(`${WEB}/contribuer`);
    verifier("accueil", "/contribuer explique GitHub et le serveur MCP",
      (await sansJs.getByRole("link", { name: "Voir le dépôt des corrigés" }).getAttribute("href")) === DEPOT &&
      (await sansJs.getByText(`${SITE}/mcp`, { exact: true }).count()) === 1);
    for (const [chemin, titre] of [["/mentions-legales", "Mentions légales"], ["/confidentialite", "Politique de confidentialité"]]) {
      const reponse = await sansJs.goto(`${WEB}${chemin}`);
      verifier("accueil", `${chemin} : 200 et titre « ${titre} »`,
        reponse?.status() === 200 && await sansJs.getByRole("heading", { level: 1, name: titre }).isVisible(), String(reponse?.status()));
    }
    // L'ancienne marque ne vit plus que dans les redirections de domaine (lib/marque.ts).
    const anciennes = [];
    for (const chemin of ["/", "/epreuves", `/epreuves/${SLUG}`, "/methode", "/contribuer", "/soutenir", "/confidentialite", "/mentions-legales", "/llms.txt"]) {
      if (/Belle Copie/i.test(await (await ctx.request.get(`${WEB}${chemin}`)).text())) anciennes.push(chemin);
    }
    verifier("accueil", "aucune page servie ne montre l'ancienne marque", anciennes.length === 0, anciennes.join(" "));
    await ctx.close();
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
        verifier("telephoneAccueil", "bandeau : ☰ et recherche visibles", await page.getByRole("button", { name: "Ouvrir le menu" }).isVisible() &&
          await page.getByRole("banner").getByRole("searchbox").isVisible());
        verifier("telephoneAccueil", "menu latéral fermé : aucun sélecteur de thème visible",
          (await page.getByRole("group", { name: "Thème d'affichage" }).count()) === 0);
        await page.getByRole("button", { name: "Ouvrir le menu" }).click();
        const dialogue = page.getByRole("dialog", { name: "Menu" });
        await dialogue.waitFor();
        const menu = dialogue.getByRole("navigation", { name: "Menu", exact: true });
        const liens = await menu.getByRole("link").allInnerTexts();
        verifier("telephoneAccueil",
          DON ? "menu latéral : Contribuer, Rechercher, Méthode, Statistiques et Soutenir (lien de don)" : "menu latéral : Contribuer, Rechercher, Méthode, Statistiques, sans Soutenir (pas de don)",
          liens.join("|") === (DON ? "Contribuer|Rechercher|Méthode|Statistiques|Soutenir" : "Contribuer|Rechercher|Méthode|Statistiques"), liens.join(" | "));
        await dialogue.evaluate((d) => Promise.all(d.getAnimations().map((a) => a.finished)));
        const boite = await dialogue.boundingBox();
        verifier("telephoneAccueil", "menu latéral collé à gauche, toute la hauteur", boite?.x === 0 && boite?.height === 800, JSON.stringify(boite));
        verifier("telephoneAccueil", "un seul sélecteur de thème, dans le menu latéral",
          (await dialogue.getByRole("group", { name: "Thème d'affichage" }).count()) === 1 &&
          (await page.getByRole("group", { name: "Thème d'affichage" }).count()) === 1);
        const categoriesMenu = await dialogue.getByRole("navigation", { name: "Catégories" }).getByRole("link").evaluateAll((a) => a.map((l) => l.getAttribute("href")));
        verifier("telephoneAccueil", "menu latéral : catégories → /epreuves?famille=…",
          categoriesMenu.length > 0 && categoriesMenu.every((h) => /^\/epreuves\?famille=[\w-]+$/.test(h)), categoriesMenu.join(" "));
        await page.screenshot({ path: join(preuves, "telephone-menu-lateral.png") });
        // Modal : Tab ne sort pas du menu ; Échap le ferme et rend le focus à ☰.
        for (let i = 0; i < 30; i += 1) await page.keyboard.press("Tab");
        const dedans = await page.evaluate(() => Boolean(document.activeElement?.closest("dialog[open]")));
        await page.keyboard.press("Escape");
        await dialogue.waitFor({ state: "hidden" });
        const retourFocus = await page.evaluate(() => document.activeElement?.getAttribute("aria-haspopup"));
        verifier("telephoneAccueil", "menu latéral : focus piégé, Échap ferme et rend le focus à ☰", dedans && retourFocus === "dialog", `${dedans} / ${retourFocus}`);
        await page.getByRole("button", { name: "Ouvrir le menu" }).click();
        await dialogue.getByRole("link", { name: "Méthode" }).click();
        await page.waitForURL((url) => url.pathname === "/methode");
        await dialogue.waitFor({ state: "hidden" });
        verifier("telephoneAccueil", "menu latéral : un lien suivi referme le menu", true, page.url());
        await page.goto(`${WEB}/`, { waitUntil: "networkidle" });
        await page.getByRole("button", { name: "Ouvrir le menu" }).click();
        await dialogue.waitFor();
        await page.mouse.click(310, 400);
        await dialogue.waitFor({ state: "hidden" });
        verifier("telephoneAccueil", "menu latéral : un toucher sur le voile le ferme", true);
      }
      if (chemin === "/epreuves") {
        await page.getByRole("button", { name: /^Filtres/ }).click();
        const panneau = page.getByRole("dialog");
        const dimensions = await panneau.boundingBox();
        verifier("telephoneAccueil", "le panneau des filtres occupe tout l’écran à 320 px", dimensions?.width === 320 && dimensions?.height === 800);
        await page.screenshot({ path: join(preuves, "telephone-panneau-filtres.png") });
        await panneau.getByRole("button", { name: "Fermer les filtres" }).click();
      }
      const { large, vue } = await page.evaluate(() => ({
        large: document.documentElement.scrollWidth,
        vue: window.innerWidth,
      }));
      verifier("telephoneAccueil", `${chemin} : aucun défilement horizontal à 320 px`, large <= vue, `${large} px pour ${vue}`);
      await page.screenshot({ path: join(preuves, capture), fullPage: true });
    }
    await ctx.close();
    // 390 px : les puces passent à la ligne et coupent les libellés longs, sans défilement horizontal.
    const etroit = await navigateur.newContext({ viewport: { width: 390, height: 844 } });
    const p390 = await etroit.newPage();
    const longue = "une recherche vraiment très longue pour éprouver la coupure des puces";
    for (const chemin of [
      "/epreuves?famille=ingenieurs&concours=Centrale-Sup%C3%A9lec&annee=2026&annee=2025&corrige=1&sujet=1",
      `/epreuves?famille=ingenieurs&q=${encodeURIComponent(longue)}`,
    ]) {
      await p390.goto(`${WEB}${chemin}`, { waitUntil: "networkidle" });
      const mesure = await p390.evaluate(() => ({
        large: document.documentElement.scrollWidth,
        vue: window.innerWidth,
        puces: [...document.querySelectorAll(".puce")].map((e) => e.getBoundingClientRect()).map((r) => [r.left, r.right]),
        defilantes: [...document.querySelectorAll(".puces")].filter((e) => e.scrollWidth > e.clientWidth).length,
      }));
      verifier("telephoneAccueil", `à 390 px, aucune puce ne dépasse la largeur et la page n'a pas de défilement horizontal (${chemin.slice(0, 40)}…)`,
        mesure.puces.length > 6 && mesure.puces.every(([g, d]) => g >= 0 && d <= mesure.vue) && mesure.large <= mesure.vue && mesure.defilantes === 0,
        `${mesure.puces.length} puces, ${mesure.large} px pour ${mesure.vue}`);
    }
    const coupee = await p390.locator(".puce--pleine .puce__texte").filter({ hasText: "Recherche" })
      .evaluate((e) => e.scrollWidth > e.clientWidth && getComputedStyle(e).textOverflow === "ellipsis");
    verifier("telephoneAccueil", "à 390 px, un libellé trop long est coupé avec des points de suspension", coupee);
    await p390.screenshot({ path: join(preuves, "telephone-puces-390.png") });
    await etroit.close();

    // La page défile dans le document : après 600 px, la ligne de la marque est sortie de
    // l'écran et le champ de recherche reste visible en haut (CSS seul).
    const iphone = await navigateur.newContext({ ...devices["iPhone 13"] });
    const tel = await iphone.newPage();
    await tel.goto(`${WEB}/epreuves?affichage=grille`, { waitUntil: "networkidle" });
    await tel.evaluate(() => window.scrollTo(0, 600));
    await tel.waitForFunction(() => window.scrollY >= 599);
    const { marque, champ, puces: basPuces } = await tel.evaluate(() => ({
      marque: document.querySelector(".entete__marque").getBoundingClientRect().bottom,
      champ: document.querySelector(".entete__recherche-champ").getBoundingClientRect().toJSON(),
      puces: Math.max(...[...document.querySelectorAll(".puces")].map((p) => p.getBoundingClientRect().bottom)),
    }));
    verifier("telephoneAccueil", "iPhone 13, 600 px défilés : marque hors écran, recherche visible en haut",
      marque <= 0 && champ.top >= 0 && champ.bottom <= 60 && await tel.getByRole("banner").getByRole("searchbox").isVisible(),
      `marque ${marque}, champ ${champ.top}–${champ.bottom}`);
    verifier("telephoneAccueil", "après 600 px de défilement, les puces ne sont plus visibles et la recherche l'est",
      basPuces <= 0 && await tel.getByRole("banner").getByRole("searchbox").isVisible(), `bas des puces ${basPuces}`);
    await tel.screenshot({ path: join(preuves, "telephone-bandeau-defile.png") });
    await iphone.close();
  },

  // Thème : Sombre forcé (choix du menu latéral, gardé dans localStorage) et préférence
  // système sombre donnent les mêmes couleurs, et `theme-color` suit le fond affiché.
  async theme(navigateur) {
    const lire = async (page) => {
      // Jetons déclarés par le bloc du choix forcé, lus calculés sur <html>.
      const jetons = await page.evaluate(() => {
        const noms = new Set();
        const parcourir = (regles) => {
          for (const regle of regles) {
            if (regle.cssRules) parcourir(regle.cssRules);
            if (/data-theme=("?)dark\1/.test(regle.selectorText ?? "")) {
              for (const nom of regle.style) if (nom.startsWith("--")) noms.add(nom);
            }
          }
        };
        for (const feuille of document.styleSheets) parcourir(feuille.cssRules);
        const style = getComputedStyle(document.documentElement);
        return Object.fromEntries([...noms].sort().map((nom) => [nom, style.getPropertyValue(nom).trim()]));
      });
      const attribut = await page.locator("html").getAttribute("data-theme");
      const couleurs = await page.locator('meta[name="theme-color"]').evaluateAll((metas) => metas.map((m) => m.content));
      return { jetons, attribut, couleurs };
    };
    const ouvrir = async (colorScheme) => {
      const ctx = await navigateur.newContext({ colorScheme });
      const page = await ctx.newPage();
      await page.goto(`${WEB}/methode`, { waitUntil: "networkidle" });
      return { ctx, page };
    };
    const sys = await ouvrir("dark");
    const systeme = await lire(sys.page);
    await sys.ctx.close();
    const cl = await ouvrir("light");
    const clair = await lire(cl.page);
    await cl.ctx.close();

    // Le visiteur choisit Sombre dans le menu latéral, puis recharge : le script d'en-tête
    // repose le thème avant la peinture, sans cookie.
    const { ctx, page } = await ouvrir("light");
    const groupe = page.getByRole("dialog", { name: "Menu" }).getByRole("group", { name: "Thème d'affichage" });
    await page.getByRole("button", { name: "Ouvrir le menu" }).click();
    await groupe.getByRole("button", { name: "Sombre" }).click();
    await page.waitForFunction(() => document.documentElement.dataset.theme === "dark");
    await page.reload({ waitUntil: "networkidle" });
    const force = await lire(page);
    await page.getByRole("button", { name: "Ouvrir le menu" }).click();
    const presse = await groupe.getByRole("button", { name: "Sombre" }).getAttribute("aria-pressed");
    const cookies = await ctx.cookies();
    await ctx.close();

    const fond = force.jetons["--color-fond"] ?? "";
    verifier("theme", "Système : pas de data-theme ; Sombre choisi puis rechargé : data-theme=dark, bouton pressé",
      systeme.attribut === null && force.attribut === "dark" && presse === "true", `${systeme.attribut} / ${force.attribut} / ${presse}`);
    verifier("theme", "Sombre forcé = préférence système sombre, jeton par jeton",
      Object.keys(force.jetons).length > 20 && JSON.stringify(systeme.jetons) === JSON.stringify(force.jetons),
      `${Object.keys(force.jetons).length} jetons`);
    verifier("theme", "le fond sombre diffère du fond clair", Boolean(fond) && fond !== clair.jetons["--color-fond"], `${fond} / ${clair.jetons["--color-fond"]}`);
    // Les méta sont celles du layout (une par `media`) : un choix forcé leur donne la même couleur.
    verifier("theme", "theme-color du choix Sombre = fond sombre affiché",
      force.couleurs.length > 0 && force.couleurs.every((c) => c.toLowerCase() === fond.toLowerCase()), JSON.stringify(force.couleurs));
    verifier("theme", "le site ne pose aucun cookie", cookies.length === 0, cookies.map((c) => c.name).join(" "));
  },

  // Référencement : canonique et index de chaque vue, Markdown des fiches, llms.txt, plan du site.
  async referencement(navigateur) {
    const ctx = await navigateur.newContext({ javaScriptEnabled: false });
    const page = await ctx.newPage();
    const tete = async (chemin) => {
      await page.goto(`${WEB}${chemin}`);
      return {
        canonical: await page.locator('link[rel="canonical"]').getAttribute("href"),
        robots: await page.locator('meta[name="robots"]').getAttribute("content").catch(() => null),
        titre: await page.title(),
        markdown: await page.locator('link[rel="alternate"][type="text/markdown"]').getAttribute("href").catch(() => null),
        ld: (await page.locator('script[type="application/ld+json"]').allTextContents()).map((t) => JSON.parse(t)["@type"]),
      };
    };
    const nue = await tete(`/epreuves/${SLUG}`);
    verifier("referencement", "fiche nue (corrigé) : indexable, canonique = adresse nue, titre « Corrigé … »",
      !/noindex/.test(nue.robots ?? "") && nue.canonical?.endsWith(`/epreuves/${SLUG}`) && /^Corrigé /.test(nue.titre), JSON.stringify(nue));
    verifier("referencement", "fiche : LearningResource et lien Markdown alternatif",
      nue.ld.includes("LearningResource") && nue.markdown?.endsWith(`/epreuves/${SLUG}.md`), JSON.stringify(nue));
    const guide = await tete(`/epreuves/${SLUG}?doc=corrige&mode=guide`);
    verifier("referencement", "corrigé guidé : indexable, canonique propre",
      !/noindex/.test(guide.robots ?? "") && guide.canonical?.endsWith(`/epreuves/${SLUG}?doc=corrige&mode=guide`) && /^Corrigé guidé /.test(guide.titre),
      JSON.stringify(guide));
    const source = await tete(`/epreuves/${SLUG}?doc=corrige&mode=guide&vue=source`);
    verifier("referencement", "vue Markdown : canonique vers la vue Lecture", source.canonical === guide.canonical, source.canonical);
    const prompt = await tete(`/epreuves/${SLUG}?doc=prompt`);
    verifier("referencement", "onglet Prompt toujours hors index", /noindex/.test(prompt.robots ?? ""), prompt.robots);

    const md = await ctx.request.get(`${WEB}/epreuves/${SLUG}.md`);
    const texteMd = await md.text();
    verifier("referencement", "/epreuves/<slug>.md : Markdown du corrigé, en-tête Link canonique",
      md.status() === 200 && /text\/markdown/.test(md.headers()["content-type"] ?? "") && /^# /.test(texteMd) &&
      /## Corrigé/.test(texteMd) && /rel="canonical"/.test(md.headers()["link"] ?? ""), `${md.status()} ${texteMd.slice(0, 80)}`);
    const inconnu = await ctx.request.get(`${WEB}/epreuves/nexiste-pas.md`);
    verifier("referencement", "Markdown d'une épreuve inconnue → 404", inconnu.status() === 404, String(inconnu.status()));

    const llms = await ctx.request.get(`${WEB}/llms.txt`);
    const texteLlms = await llms.text();
    verifier("referencement", "/llms.txt : Markdown des fiches, serveur MCP, concours",
      llms.status() === 200 && /\{slug\}\.md/.test(texteLlms) && /\/mcp/.test(texteLlms), texteLlms.slice(0, 120));

    const plan = await (await ctx.request.get(`${WEB}/sitemap.xml`)).text();
    verifier("referencement", "plan du site : fiche nue, corrigé guidé et pages de catalogue par concours",
      plan.includes(`/epreuves/${SLUG}</loc>`) && plan.includes(`/epreuves/${SLUG}?doc=corrige&amp;mode=guide</loc>`) && /epreuves\?[^<]*concours=/.test(plan),
      `${(plan.match(/<loc>/g) ?? []).length} adresses`);

    const filtre = await tete("/epreuves?concours=D%C3%A9mo&filiere=MP&sort=anciennes&q=maths");
    verifier("referencement", "catalogue filtré : recherche par mot-clé hors index, canonique sans q ni tri",
      /noindex/.test(filtre.robots ?? "") && /concours=/.test(filtre.canonical ?? "") && !/[?&](q|sort)=/.test(filtre.canonical ?? ""), JSON.stringify(filtre));
    const banque = await tete("/epreuves?concours=D%C3%A9mo&filiere=MP");
    verifier("referencement", "catalogue banque × filière : indexable, titre propre",
      !/noindex/.test(banque.robots ?? "") && /Démo/.test(banque.titre) && /MP/.test(banque.titre), JSON.stringify(banque));
    await ctx.close();
  },

  // Serveur MCP public (/mcp) : sans état, POST JSON-RPC seulement, outils de lecture.
  async mcp(navigateur) {
    const ctx = await navigateur.newContext();
    const appel = (corps) => ctx.request.post(`${WEB}/mcp`, {
      headers: { "Content-Type": "application/json", Accept: "application/json, text/event-stream" },
      data: { jsonrpc: "2.0", id: 1, ...corps },
    });
    const get = await ctx.request.get(`${WEB}/mcp`);
    verifier("mcp", "GET /mcp → 405 (serveur sans état)", get.status() === 405, String(get.status()));
    const options = await ctx.request.fetch(`${WEB}/mcp`, { method: "OPTIONS" });
    verifier("mcp", "OPTIONS /mcp → 204, CORS ouvert en POST",
      options.status() === 204 && options.headers()["access-control-allow-origin"] === "*" &&
      /POST/.test(options.headers()["access-control-allow-methods"] ?? ""), String(options.status()));
    const liste = await (await appel({ method: "tools/list" })).json();
    const outils = (liste.result?.tools ?? []).map((t) => t.name).sort();
    const attendus = ["fetch", "lire_corrige", "lire_epreuve", "lire_rapport_jury", "lire_sujet", "rechercher_epreuves", "search"];
    verifier("mcp", "tools/list : les sept outils de lecture", JSON.stringify(outils) === JSON.stringify(attendus), outils.join(" "));
    const recherche = await (await appel({ method: "tools/call", params: { name: "rechercher_epreuves", arguments: { texte: "maths" } } })).json();
    const trouve = JSON.parse(recherche.result?.content?.[0]?.text ?? "{}");
    verifier("mcp", "rechercher_epreuves « maths » : des épreuves, toutes de maths",
      (trouve.epreuves?.length ?? 0) > 0 && trouve.epreuves.every((e) => /math/i.test(`${e.matiere} ${e.titre}`)),
      `${trouve.total} au total, ${trouve.epreuves?.length ?? 0} sur la page`);
    const fiche = await (await appel({ method: "tools/call", params: { name: "lire_epreuve", arguments: { slug: SLUG } } })).json();
    verifier("mcp", "lire_epreuve sur la démo répond sans erreur",
      !fiche.error && !fiche.result?.isError && (fiche.result?.content?.[0]?.text ?? "").includes(SLUG), (fiche.result?.content?.[0]?.text ?? JSON.stringify(fiche)).slice(0, 120));
    const faux = await (await appel({ method: "tools/call", params: { name: "rechercher_epreuves", arguments: { q: "maths" } } })).json();
    verifier("mcp", "argument inconnu (q au lieu de texte) → erreur qui le nomme",
      Boolean(faux.error || faux.result?.isError) && /"q"|\bq\b/.test(JSON.stringify(faux)), JSON.stringify(faux).slice(0, 160));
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
